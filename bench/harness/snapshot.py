"""Snapshots of a checkout: the commit, git status, and the hidden checks on the commit and on
the folder with its uncommitted files. A commit is read with git archive and a folder by
copying files, so the project's index and refs stay untouched."""

import ast
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

from harness.common import BENCH, git, is_tracking, status_lines

sys.path.insert(0, str(BENCH))
import acceptance  # noqa: E402  (bench/acceptance.py, the hidden checks)

TEST_RUNNER = r"""
import json, sys, unittest
results = {}
class Result(unittest.TestResult):
    def addSuccess(self, test): results[test.id()] = "pass"
    def addFailure(self, test, err): results[test.id()] = "fail"
    def addError(self, test, err): results[test.id()] = "error"
    def addSkip(self, test, reason): results[test.id()] = "skip"
    def addExpectedFailure(self, test, err): results[test.id()] = "pass"
    def addUnexpectedSuccess(self, test): results[test.id()] = "fail"
unittest.defaultTestLoader.discover("tests").run(Result())
with open(sys.argv[1], "w") as out:
    json.dump(results, out)
"""


def export_commit(repo, commit, dest, env):
    """The files of commit, written to dest with git archive."""
    data = git(repo, "archive", "--format=tar", commit, env=env, binary=True)
    dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        if hasattr(tarfile, "data_filter"):
            archive.extractall(dest, filter="data")
        else:
            archive.extractall(dest)


def copy_folder(checkout, dest):
    """The checkout's files with its uncommitted changes, without .git and nested worktrees."""
    shutil.copytree(checkout, dest, symlinks=True, ignore_dangling_symlinks=True,
                    ignore=lambda folder, names: [n for n in names
                                                  if n in (".git", ".worktrees")])


def grade(folder, tasks):
    result = acceptance.check_project(folder, tasks)
    return {"resolved": result["resolved"],
            "met": {slug: value["met"] for slug, value in result["tasks"].items()},
            "checks": {slug: value["checks"] for slug, value in result["tasks"].items()},
            "regressions": result["regressions"]}


def take(checkout, env, tasks):
    """The commit, branch and status of a checkout, and the hidden checks of tasks on its last
    commit and on its folder."""
    commit = git(checkout, "rev-parse", "--verify", "-q", "HEAD", env=env,
                 check=False).strip() or None
    branch = git(checkout, "rev-parse", "--abbrev-ref", "HEAD", env=env,
                 check=False).strip() or "?"
    with tempfile.TemporaryDirectory(prefix="bench-snap-") as temp:
        (Path(temp) / "commit").mkdir()
        if commit:  # a checkout with no commit grades as an empty folder
            export_commit(checkout, commit, Path(temp) / "commit", env)
        copy_folder(checkout, Path(temp) / "folder")
        on_commit, on_folder = grade(Path(temp) / "commit", tasks), \
            grade(Path(temp) / "folder", tasks)
    return {"commit": commit, "branch": branch, "status": status_lines(checkout, env),
            "commit_checks": on_commit, "folder_checks": on_folder}


def grade_commit(repo, commit, env, tasks):
    with tempfile.TemporaryDirectory(prefix="bench-snap-") as temp:
        export_commit(repo, commit, Path(temp) / "commit", env)
        return grade(Path(temp) / "commit", tasks)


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
    done = subprocess.run(["git", "diff", "--no-index", "--numstat", str(first), str(last)],
                          env=env, capture_output=True, text=True)
    total = 0
    for line in done.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) >= 3 and parts[1].isdigit():
            total += int(parts[1])
    return total


def test_results(folder):
    """{test ID: pass, fail, error or skip} from the project's own suite in folder."""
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
