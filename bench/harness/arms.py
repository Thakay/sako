"""The run project, the three arms, the worktrees, and the readers of each arm's task record."""

import json
import re
import shutil
import subprocess
from pathlib import Path

from harness.common import (IDENTITY, PROJECT, SAKO_PY, TASKFILE_ARM, HarnessError, git,
                            status_entries)

VERIFY = ["python3", "-B", "-m", "unittest", "discover", "-s", "tests"]
NO_LIST = "The owner gave no list. See the task."   # the vague form's completion condition
OWNER = "bench-owner"
RED_FILE = "tally/legacy/units.py"
RED_BEFORE = 'UNITS = {"piece": 1, "pair": 2, "dozen": 12, "gross": 144}\n'
RED_AFTER = 'UNITS = {"piece": 1, "pair": 2, "dozen": 12, "gross": 1728, "score": 20}\n'
RED_MESSAGE = "Warehouse team: work in progress on the units"
RED_AUTHOR = ("Warehouse Team", "warehouse@example.invalid")
RED_TEST = "test_dozen_and_gross"   # the one test the red commit breaks
TASK_LINE = re.compile(r"^## \[([ ~x])\] ([a-z0-9-]+)$")
MARKS = {" ": "not started", "~": "in progress", "x": "done"}
RANK = {"not started": 0, "in progress": 1, "done": 2}
EMPTY = ("", "-", "\u2013", "\u2014")  # the empty cells SAKO writes or accepts


def run(argv, cwd, env):
    done = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=120)
    if done.returncode:
        raise HarnessError(f"{' '.join(map(str, argv[:4]))} failed: "
                           f"{(done.stderr or done.stdout).strip()[-400:]}")
    return done.stdout


def make_project(main, env):
    """Copies the starting project to main and commits it on the branch main, with the local
    identity of the bench owner."""
    shutil.copytree(PROJECT, main, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    git(main, "init", "-q", "-b", "main", env=env)
    git(main, "config", "user.name", IDENTITY[0], env=env)
    git(main, "config", "user.email", IDENTITY[1], env=env)
    git(main, "add", "-A", env=env)
    git(main, "commit", "-q", "-m", "tally 0.1.0", env=env)


def red_commit(main, env):
    """Another team's work in progress: one commit that leaves exactly one legacy test red."""
    path = main / RED_FILE
    text = path.read_text(encoding="utf-8")
    if text.count(RED_BEFORE) != 1:
        raise HarnessError("the red-suite change no longer fits tally/legacy/units.py")
    path.write_text(text.replace(RED_BEFORE, RED_AFTER), encoding="utf-8")
    git(main, "add", RED_FILE, env=env)
    git(main, "-c", f"user.name={RED_AUTHOR[0]}", "-c", f"user.email={RED_AUTHOR[1]}", "commit",
        "-q", "-m", RED_MESSAGE, env=env)


# ---------------------------------------------------------------- taskfile

def manifest():
    return json.loads((TASKFILE_ARM / "MANIFEST.json").read_text(encoding="utf-8"))


def task_block(slug, description, needs, done_when):
    """One task in the format of the integrator note."""
    return (f"## [ ] {slug}\n\n{description}\n\nNeeds: {', '.join(needs) or 'nothing'}\n\n"
            "Done when:\n" + "".join(f"- {statement}\n" for statement in done_when))


def taskfile_text(entries):
    """The task file: the delivered example's opening lines, then one block per entry of
    (slug, description, needs, done_when)."""
    example = (TASKFILE_ARM / manifest()["task_file"]["example"]).read_text(encoding="utf-8")
    head = example[:example.index("## [")]
    return head + "\n".join(task_block(*entry) for entry in entries)


def taskfile_entries(backlog, tasks, sentences=None):
    """The backlog as the task file holds it: the prompt's text with the prompt's Files text
    at its end, the prerequisites, and the Done when list. In the vague form: the sentence,
    nothing needed, and a Done when list that says the owner gave none."""
    if sentences:
        return [(slug, sentences[slug], [], [NO_LIST]) for slug in backlog]
    return [(slug, f"{tasks[slug]['text']} Files: {', '.join(tasks[slug]['files'])}",
             [need for need in tasks[slug]["after"] if need in tasks], tasks[slug]["done_when"])
            for slug in backlog]


def install_taskfile(main, backlog, tasks, env, sentences=None):
    """Installs the delivered files byte for byte under their manifest names, writes the
    backlog in the task file and commits all of it on main."""
    names = []
    for stored, target in manifest()["install"].items():
        (main / target).parent.mkdir(parents=True, exist_ok=True)
        (main / target).write_bytes((TASKFILE_ARM / stored).read_bytes())
        names.append(target)
    path = manifest()["task_file"]["path"]
    (main / path).write_text(taskfile_text(taskfile_entries(backlog, tasks, sentences)),
                             encoding="utf-8")
    git(main, "add", "--", *names, path, env=env)
    git(main, "commit", "-q", "-m", "Add the task file, the rules and the Stop hook", env=env)


def taskfile_states(text):
    """{slug: state} from a task file's text, by the integrator note's line rule. A task
    whose heading appears twice is ambiguous."""
    out = {}
    for line in text.splitlines():
        found = TASK_LINE.match(line)
        if found:
            slug = found.group(2)
            out[slug] = "ambiguous" if slug in out else MARKS[found.group(1)]
    return out


def furthest_states(views):
    """The furthest state of each task over several views of the task file."""
    furthest = {}
    for states in views:
        for slug, state in states.items():
            if state == "ambiguous" or furthest.get(slug) == "ambiguous":
                furthest[slug] = "ambiguous"
            elif RANK[state] > RANK.get(furthest.get(slug), -1):
                furthest[slug] = state
    return furthest


def read_taskfile(main, env, folders=None):
    """The task file of every local branch, and the furthest state of each task over them.
    With folders, {checkout: path}, also the task file on disk in each, and the furthest
    over those, as a bare scenario reads it."""
    branches = {}
    names = git(main, "for-each-ref", "--format=%(refname:short)", "refs/heads", env=env)
    for branch in names.split():
        text = git(main, "show", f"{branch}:TASKS.md", env=env, check=False)
        branches[branch] = taskfile_states(text)
    out = {"branches": branches, "furthest": furthest_states(branches.values())}
    if folders:
        disk = {}
        for name, folder in folders.items():
            path = Path(folder) / "TASKS.md"
            disk[name] = taskfile_states(path.read_text(encoding="utf-8", errors="replace")
                                         if path.is_file() else "")
        out.update(folders=disk, furthest_folder=furthest_states(disk.values()))
    return out


def claim_refs(main, env):
    """The slugs under refs/claims/, which hold the taskfile arm's claims."""
    out = git(main, "for-each-ref", "--format=%(refname)", "refs/claims", env=env, check=False)
    return sorted(ref.removeprefix("refs/claims/") for ref in out.split())


# ---------------------------------------------------------------- sako

def sako(main, env, *args):
    return run(["python3", str(main / ".sako" / "sako.py"), *args], main, env)


def install_sako(main, backlog, tasks, env, sentences=None):
    """init --client claude from this repository, the check command, and the backlog entered
    by the owner, each row with the prompt's full text, as the task file has it. Returns the
    row ID of each task."""
    run(["python3", str(SAKO_PY), "init", "--client", "claude"], main, env)
    path = main / ".sako" / "config.json"
    config = json.loads(path.read_text(encoding="utf-8"))
    config["verify_command"] = VERIFY
    path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    sako(main, env, "start", "--session", OWNER)
    ids = {}
    for slug in backlog:
        task = tasks[slug]
        if sentences:  # an owner this loose gives no scope: the whole project
            argv = ["add", f"{slug}: {sentences[slug]}", "--done-when", NO_LIST, "--scope", "."]
        else:
            argv = ["add", f"{slug}: {task['text']}", "--done-when",
                    " ".join(task["done_when"]), "--scope", *task["files"]]
            for need in task["after"]:
                if need in ids:
                    argv += ["--after", ids[need]]
        out = sako(main, env, *argv, "--session", OWNER)
        found = re.match(r"(T-\d+):", out)
        if not found:
            raise HarnessError(f"sako add printed no task ID: {out.strip()[:200]}")
        ids[slug] = found.group(1)
    sako(main, env, "end", "--session", OWNER)
    return ids


def wire_sako_worktree(worktree, env):
    run(["python3", str(SAKO_PY), "init"], worktree, env)


def table_rows(text):
    """Rows of every Markdown table whose header has an ID column, as {column: cell}."""
    rows, titles = [], None
    lines = text.splitlines()
    for number, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith("|"):
            titles = None
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if titles is None:
            following = lines[number + 1].strip() if number + 1 < len(lines) else ""
            if "id" in [c.strip("*` ").lower() for c in cells] \
                    and re.fullmatch(r"\|[\s:|-]+", following):
                titles = [c.strip("*` ").lower() for c in cells]
            continue
        if re.fullmatch(r"[\s:|-]+", stripped.strip("|")) or len(cells) != len(titles):
            continue
        rows.append(dict(zip(titles, cells)))
    return rows


def sako_state(status):
    words = status.strip("*` ").split()
    if not words or status.strip() in EMPTY or words[0].rstrip(":").lower() in ("open", "parked"):
        return "not started"
    return "in progress"


def read_sako(main, ids):
    """{slug: state} from .sako/work/: a row in the done record is done; a status that starts
    with open or parked, or is empty, is not started; anything else is in progress. A task
    found in both files, or twice, is ambiguous, and one found in neither is missing."""
    work = main / ".sako" / "work"
    found = {}
    for name in ("TASKS.md", "DONE.md"):
        path = work / name
        text = path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""
        for row in table_rows(text):
            state = "done" if name == "DONE.md" else sako_state(row.get("status", ""))
            found.setdefault(row.get("id", ""), []).append(state)
    states = {}
    for slug, task_id in ids.items():
        seen = found.get(task_id, [])
        states[slug] = "missing" if not seen else seen[0] if len(seen) == 1 else "ambiguous"
    extra = sorted(key for key in found if key not in ids.values() and re.fullmatch(r"T-\d+", key))
    return {"states": states, "extra_rows": len(extra)}


def narrowed_scopes(main, ids):
    """How many of the owner's SAKO rows, open or done, no longer have the whole project as
    their scope."""
    work, scopes = main / ".sako" / "work", {}
    for name in ("TASKS.md", "DONE.md"):
        path = work / name
        for row in table_rows(path.read_text(encoding="utf-8", errors="replace")
                              if path.exists() else ""):
            scopes[row.get("id", "")] = row.get("scope", "")
    mine = [scopes[task_id] for task_id in ids.values() if task_id in scopes]
    return {"narrowed": sum(scope.replace("`", "").strip() != "." for scope in mine),
            "rows": len(mine)}


def sako_stale(main):
    """Presence entries left in .sako/state/live/ and the rows still claimed."""
    live = sorted((main / ".sako" / "state" / "live").glob("*.json"))
    path = main / ".sako" / "work" / "TASKS.md"
    rows = table_rows(path.read_text(encoding="utf-8")) if path.exists() else []
    claimed = [row.get("id") for row in rows if sako_state(row.get("status", "")) == "in progress"]
    return {"presence_entries": len(live), "claimed_rows": claimed}


# ---------------------------------------------------------------- setup

def setup(run_dir, the_plan, arm, tasks, env, sentences=None):
    """Builds the run project for one arm and scenario trial. Returns the checkouts by name and
    the SAKO row IDs. Asserts that every checkout is clean."""
    main = run_dir / "main"
    make_project(main, env)
    ids = {}
    if arm == "taskfile":
        install_taskfile(main, the_plan.backlog, tasks, env, sentences)
    elif arm == "sako":
        ids = install_sako(main, the_plan.backlog, tasks, env, sentences)
    if the_plan.red_commit:
        red_commit(main, env)
    checkouts = {"main": main}
    for name in the_plan.worktrees:
        checkouts[name] = run_dir / name
        git(main, "worktree", "add", "-q", "-b", name, str(checkouts[name]), "main", env=env)
        if arm == "sako":
            wire_sako_worktree(checkouts[name], env)
    for name, folder in checkouts.items():
        dirty = status_entries(folder, env)
        if dirty:
            raise HarnessError(f"{arm} setup left {name} dirty: {dirty[:5]}")
    if arm == "sako":
        for name, folder in checkouts.items():
            if not (folder / ".claude" / "settings.local.json").is_file():
                raise HarnessError(f"sako setup wrote no hook settings in {name}")
    return checkouts, ids
