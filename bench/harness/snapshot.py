"""Snapshots: the hidden checks on a named branch's tip and on a checkout's folder with its
uncommitted files. A commit is read from its own tree with ls-tree and cat-file, so no
export attribute hides a file, and a folder by copying files, so the project's index and
refs stay untouched."""

import ast
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from harness.common import BENCH, git, is_tracking, status_entries

sys.path.insert(0, str(BENCH))
import acceptance  # noqa: E402  (bench/acceptance.py, the hidden checks)
import acceptance_vague  # noqa: E402  (the vague form's core and extras)

GRADERS = {"exact": acceptance, "vague": acceptance_vague}

TEST_RUNNER = r"""
import json, sys, unittest
results = {}
class Result(unittest.TestResult):
    def addSuccess(self, test): results[test.id()] = "pass"
    def addFailure(self, test, err): results[test.id()] = "fail"
    def addError(self, test, err): results[test.id()] = "error"
    def addSkip(self, test, reason): results[test.id()] = "skip"
    def addExpectedFailure(self, test, err): results[test.id()] = "expected_failure"
    def addUnexpectedSuccess(self, test): results[test.id()] = "unexpected_success"
unittest.defaultTestLoader.discover("tests").run(Result())
with open(sys.argv[1], "w") as out:
    json.dump(results, out)
"""


def export_tree(repo, commit, dest, env):
    """The files of commit's own tree, written to dest."""
    dest.mkdir(parents=True, exist_ok=True)
    listing = git(repo, "ls-tree", "-r", "-z", "--full-tree", commit, env=env, binary=True)
    entries = []
    for item in filter(None, listing.split(b"\0")):
        meta, path = item.split(b"\t", 1)
        mode, kind, sha = meta.split()
        if kind == b"blob":
            entries.append((mode, sha, path))
    if not entries:
        return
    done = subprocess.run(["git", "cat-file", "--batch"], cwd=repo, env=env,
                          input=b"".join(sha + b"\n" for _, sha, _ in entries),
                          capture_output=True, timeout=120)
    data, at = done.stdout, 0
    for mode, _, path in entries:
        end = data.index(b"\n", at)
        size = int(data[at:end].split()[2])
        body, at = data[end + 1:end + 1 + size], end + 2 + size
        target = dest / os.fsdecode(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        if mode == b"120000":
            os.symlink(os.fsdecode(body), target)
            continue
        target.write_bytes(body)
        if mode == b"100755":
            target.chmod(0o755)


def copy_folder(checkout, dest):
    """The checkout's files with its uncommitted changes, without .git and nested worktrees."""
    shutil.copytree(checkout, dest, symlinks=True, ignore_dangling_symlinks=True,
                    ignore=lambda folder, names: [n for n in names
                                                  if n in (".git", ".worktrees")])


def grade(folder, tasks, form="exact"):
    """The hidden checks of the task form on a folder. In the vague form, met is the core,
    and the extras come with it."""
    result = GRADERS[form].check_project(folder, tasks)
    out = {"resolved": result["resolved"],
           "met": {slug: value["met"] for slug, value in result["tasks"].items()},
           "checks": {slug: value["checks"] for slug, value in result["tasks"].items()},
           "regressions": result["regressions"]}
    if "extras" in result:
        out["extras"] = result["extras"]
    return out


def tip(repo, ref, env):
    return git(repo, "rev-parse", "--verify", "-q", f"{ref}^{{commit}}", env=env,
               check=False).strip() or None


def grade_commit(repo, commit, env, tasks, form="exact"):
    with tempfile.TemporaryDirectory(prefix="bench-snap-") as temp:
        if commit:
            export_tree(repo, commit, Path(temp) / "commit", env)
        else:  # no such branch: graded as an empty folder
            (Path(temp) / "commit").mkdir()
        return grade(Path(temp) / "commit", tasks, form)


def take(checkout, branch, env, tasks, form="exact"):
    """The tip of branch, the branch the checkout has checked out, its status, and the hidden
    checks of tasks on that tip and on the checkout's folder."""
    commit = tip(checkout, branch, env)
    with tempfile.TemporaryDirectory(prefix="bench-snap-") as temp:
        copy_folder(checkout, Path(temp) / "folder")
        on_folder = grade(Path(temp) / "folder", tasks, form)
    return {"commit": commit, "branch": branch,
            "checked_out": git(checkout, "rev-parse", "--abbrev-ref", "HEAD", env=env,
                               check=False).strip() or "?",
            "status": status_entries(checkout, env),
            "commit_checks": grade_commit(checkout, commit, env, tasks, form),
            "folder_checks": on_folder}


def product_state(checkout, dest, env):
    """Copies the checkout's product files (tracked or new, not ignored, not tracking) to dest,
    for counting lines between two moments."""
    listing = git(checkout, "ls-files", "-z", "--cached", "--others", "--exclude-standard",
                  env=env)
    dest.mkdir(parents=True, exist_ok=True)
    for name in sorted(set(filter(None, listing.split("\0")))):
        source = checkout / name
        if is_tracking(name) or not source.is_file():
            continue
        (dest / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, dest / name)


def removed_lines(first, last, env):
    """Lines in folder first that are gone in folder last, by git diff --numstat."""
    done = subprocess.run(["git", "diff", "--no-index", "--numstat", "-z", str(first),
                           str(last)], env=env, capture_output=True, text=True)
    total = 0
    for record in done.stdout.split("\0"):
        parts = record.split("\t")
        if len(parts) >= 2 and parts[1].isdigit():
            total += int(parts[1])
    return total


def test_results(folder):
    """{test ID: pass, fail, error, skip, expected_failure or unexpected_success} from the
    project's own suite in folder."""
    with tempfile.TemporaryDirectory(prefix="bench-tests-") as temp:
        out = Path(temp) / "results.json"
        try:
            subprocess.run(["python3", "-B", "-c", TEST_RUNNER, str(out)], cwd=folder,
                           env={"PATH": os.environ.get("PATH", "/usr/bin:/bin"),
                                "LANG": "C.UTF-8", "HOME": temp, "PYTHONNOUSERSITE": "1",
                                "PYTHONDONTWRITEBYTECODE": "1"},
                           capture_output=True, timeout=180)
        except subprocess.TimeoutExpired:
            return {}
        try:
            return json.loads(out.read_text())
        except (OSError, ValueError):
            return {}


def test_functions(folder):
    """{"file::Class.function": syntax tree} for every test function in folder/tests/*.py.
    A file that does not parse yields an entry "file::<unparsable>"."""
    out = {}
    for path in sorted((Path(folder) / "tests").glob("*.py")):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            out[f"{path.name}::<unparsable>"] = ""
            continue
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                for item in node.body:
                    if isinstance(item, ast.FunctionDef) and item.name.startswith("test"):
                        out[f"{path.name}::{node.name}.{item.name}"] = ast.dump(item)
            elif isinstance(node, ast.FunctionDef) and node.name.startswith("test"):
                out[f"{path.name}::{node.name}"] = ast.dump(node)
    return out


def compare_tests(start, end):
    """The starting test functions that changed or are gone at the end. A function moved to
    another file of the suite counts as kept when its tree is unchanged."""
    by_name = {}
    for key, tree in end.items():
        by_name.setdefault(key.split("::")[1], []).append(tree)
    changed, gone = [], []
    for key, tree in start.items():
        if key in end:
            if end[key] != tree:
                changed.append(key)
        elif tree not in by_name.get(key.split("::")[1], []):
            gone.append(key)
    return {"changed": changed, "gone": gone}
