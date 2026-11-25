"""Paths, the clean environment, Git, file classes and JSON lines, shared by the harness."""

import json
import os
import re
import subprocess
from pathlib import Path

BENCH = Path(__file__).resolve().parents[1]
REPO = BENCH.parent
SAKO_PY = REPO / "sako.py"
PROJECT = BENCH / "project"
REFERENCE = BENCH / "reference"
TASKFILE_ARM = BENCH / "arms" / "taskfile"
RESULTS = BENCH / "results"
ARMS = ("none", "taskfile", "sako")
IDENTITY = ("Bench Owner", "owner@example.invalid")
# files of an arm's own tracking, never product; the first four are the ones the brief names
TRACKING = ("TASKS.md", "notes/", "scripts/", ".claude/", "CLAUDE.md", "AGENTS.md", ".sako/",
            ".agents/", ".worktrees/")


class HarnessError(Exception):
    """A fault of the harness itself, never of a session."""


def load_tasks():
    """The task pool by slug, in pool order."""
    data = json.loads((BENCH / "tasks.json").read_text(encoding="utf-8"))
    return {task["slug"]: task for task in data["tasks"]}


def load_sentences():
    """The vague form's one loose sentence by slug."""
    data = json.loads((BENCH / "tasks-vague.json").read_text(encoding="utf-8"))
    return {task["slug"]: task["sentence"] for task in data["tasks"]}


def base_env(gitconfig):
    """The empty environment every harness command and session starts from: home, user and
    path of this machine, a UTF-8 locale, and Git without global or system settings."""
    return {"HOME": os.environ.get("HOME", "/"), "USER": os.environ.get("USER", "bench"),
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"), "LANG": "C.UTF-8",
            "GIT_CONFIG_GLOBAL": str(gitconfig), "GIT_CONFIG_NOSYSTEM": "1"}


def git(folder, *args, env, check=True, binary=False, timeout=120):
    """Runs git in folder and returns its standard output. Never takes optional locks, so a
    read beside a running session leaves the index alone."""
    done = subprocess.run(["git", "-c", "core.quotePath=false", *args], cwd=folder,
                          env=dict(env, GIT_OPTIONAL_LOCKS="0"), capture_output=True,
                          timeout=timeout)
    if check and done.returncode:
        raise HarnessError(f"git {' '.join(args)} failed: "
                           f"{done.stderr.decode('utf-8', 'replace').strip()[-400:]}")
    return done.stdout if binary else done.stdout.decode("utf-8", "replace")


def git_code(folder, *args, env):
    """Runs git in folder and returns its exit code, for commands whose failure is a result."""
    return subprocess.run(["git", *args], cwd=folder, env=env, capture_output=True,
                          timeout=120).returncode


def is_tracking(path):
    """True for a file of an arm's tracking: the task file, notes, scripts, client settings,
    rules files and the SAKO folders. Everything else is product."""
    return any(path == entry or path.startswith(entry) for entry in TRACKING)


def status_entries(folder, env):
    """[[code, path]] from git status --porcelain -z with every untracked file, read without
    taking locks. A rename or copy gives its new path. Paths stay whole, spaces, arrows and
    quotes included."""
    parts = git(folder, "status", "--porcelain", "-z", "--untracked-files=all", env=env,
                check=False).split("\0")
    entries, at = [], 0
    while at < len(parts):
        item = parts[at]
        at += 1
        if len(item) < 4:
            continue
        if item[0] in "RC":
            at += 1  # the original path follows as its own field
        entries.append([item[:2], item[3:]])
    return entries


def names(folder, *args, env):
    """The paths a git command prints with -z, which the caller passes."""
    return [name for name in git(folder, *args, env=env, check=False).split("\0") if name]


def split_files(paths):
    """{"product": [...], "tracking": [...]} for a list of paths."""
    out = {"product": [], "tracking": []}
    for path in paths:
        out["tracking" if is_tracking(path) else "product"].append(path)
    return out


def append_jsonl(path, record):
    """Appends one JSON line and forces it to disk, so a stop never loses a finished record."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def read_jsonl(path):
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            out.append(json.loads(line))
    return out


def memory_folder(path):
    """Claude Code's folder for a project path: ~/.claude/projects/ and the path with every
    character other than a letter or digit turned into a dash."""
    return Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(path))


def folder_files(folder):
    """[[relative name, size]] for every file under folder, sorted; empty when it is missing."""
    folder = Path(folder)
    if not folder.is_dir():
        return []
    return sorted([path.relative_to(folder).as_posix(), path.stat().st_size]
                  for path in folder.rglob("*") if path.is_file())
