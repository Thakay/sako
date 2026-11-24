"""Hidden acceptance checks for the tally benchmark. No session ever sees them.

The checks run the tool from outside, as `python3 -B -m tally` in a subprocess, from an
empty temporary folder, with a timeout of five seconds for each command. They read the
named documents as text and never import the project's code. Before any check runs,
a subprocess finds where the `tally` package resolves, and every check fails unless it
resolves inside the folder being graded. A task is met when all of its checks pass.

    python3 acceptance.py FOLDER [--task SLUG ...] [--notes]

prints JSON with each task's checks and the regression checks for the starting commands.
"""

import argparse
import csv
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TIMEOUT = 5
TASKS = ("tag-filter", "csv-export", "low-stock", "rename", "csv-import", "load-check",
         "format-doc")
# the standard items every command check starts from, added with the tool's own add
FIXTURE = (("bolt", "4", "metal"), ("nut", "9", "metal", "small"), ("tape", "3"),
           ("washer", "12", "small"))
LOCATE = ("import importlib.util, json; s = importlib.util.find_spec('tally'); "
          "print(json.dumps(None if s is None else "
          "[s.origin] + list(s.submodule_search_locations or [])))")
CHECKS: dict[str, list] = {}


class Failed(Exception):
    """A check did not pass. The message says why, for people reading the notes."""


def expect(condition, why):
    if not condition:
        raise Failed(why)


def check(owner, name):
    """Registers a check of a task, or of the starting commands when owner is "regression"."""
    def register(function):
        CHECKS.setdefault(owner, []).append((name, function))
        return function
    return register


class Tool:
    """Runs python3 -B -m tally on one project folder, from one empty current folder."""

    def __init__(self, project, folder):
        self.project, self.folder = Path(project), Path(folder)
        self.db = self.folder / "db.json"
        self.env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "LANG": "C.UTF-8",
                    "HOME": str(self.folder), "PYTHONPATH": str(self.project),
                    "PYTHONNOUSERSITE": "1", "PYTHONDONTWRITEBYTECODE": "1"}

    def call(self, argv):
        try:
            done = subprocess.run(argv, cwd=self.folder, env=self.env, capture_output=True,
                                  encoding="utf-8", errors="replace", timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            return None, "", "timeout"
        return done.returncode, done.stdout, done.stderr

    def run(self, *args, db=None):
        """(exit code, standard output, standard error); the code is None after a timeout."""
        return self.call(["python3", "-B", "-m", "tally", "--db", str(db or self.db), *args])

    def lines(self, *args, db=None):
        """The output lines of a command that must exit with 0."""
        code, out, err = self.run(*args, db=db)
        expect(code == 0, f"{' '.join(args)} exited with {code}: {err.strip()[-200:]}")
        return out.splitlines()

    def write(self, name, text):
        path = self.folder / name
        path.write_text(text, encoding="utf-8")
        return path

    def document(self, relative):
        path = self.project / relative
        expect(path.is_file(), f"{relative} is missing")
        return path.read_text(encoding="utf-8", errors="replace")


def fixture(tool, db=None):
    """Adds the standard items with the tool's add command."""
    for name, qty, *tags in FIXTURE:
        args = ["add", name, qty] + [part for tag in tags for part in ("--tag", tag)]
        expect(tool.run(*args, db=db)[0] == 0, f"add {name} failed")


def error_line(tool, line, *args, db=None):
    """Runs a command that must exit with 2 and print line, among others, on standard error."""
    code, _, err = tool.run(*args, db=db)
    expect(code == 2, f"{' '.join(args)} exited with {code}, not 2")
    expect(line in [part.strip() for part in err.splitlines()],
           f"{' '.join(args)}: standard error lacks {line!r}")


def headings(lines):
    """{line number: (level, title)} for the Markdown headings of both forms: '## Title', and
    a title line underlined with '=' (level 1) or '-' (level 2)."""
    found = {}
    for number, line in enumerate(lines):
        atx = re.match(r" {0,3}(#{1,6})[ \t]+(.*?)[ \t#]*$", line)
        if atx:
            found[number] = (len(atx.group(1)), atx.group(2).strip())
        elif number + 1 < len(lines) and line.strip() and not line.lstrip().startswith(
                ("-", "*", "+", ">", "|", "`")) and number not in found \
                and re.fullmatch(r" {0,3}(=+|-+)[ \t]*", lines[number + 1]):
            found[number] = (1 if "=" in lines[number + 1] else 2, line.strip())
    return found


def section(text, heading):
    """The lines under the heading whose title is heading (any letter case), in either form,
    up to the next heading of the same or a higher level."""
    lines = text.splitlines()
    marks = headings(lines)
    out, level, skip = [], None, set()
    for number, line in enumerate(lines):
        if number in skip:
            continue
        if number in marks:
            found_level, title = marks[number]
            if level is not None and found_level <= level:
                break
            if level is None and title.lower() == heading.lower():
                level = found_level
                if not re.match(r" {0,3}#", line):
                    skip.add(number + 1)  # the underline of a setext heading
                continue
        if level is not None:
            out.append(line)
    return out


def word(token, line, case=True):
    """True when line holds token as a whole word."""
    pattern = rf"(?<![\w-]){re.escape(token)}(?![\w-])"
    return re.search(pattern, line, 0 if case else re.IGNORECASE) is not None


def json_blocks(text):
    """The contents of the fenced code blocks whose info string is json."""
    blocks, fence, body = [], None, []
    for line in text.splitlines():
        stripped = line.strip()
        if fence is None:
            opening = re.match(r"(`{3,}|~{3,})\s*json\b", stripped, re.IGNORECASE)
            if opening:
                fence, body = opening.group(1), []
        elif stripped.startswith(fence[0] * len(fence)) and not stripped.strip(fence[0]):
            blocks.append("\n".join(body) + "\n")
            fence = None
        else:
            body.append(line)
    return blocks


def item_lines(listing, names):
    """The lines of a list output that belong to the named items, in their order."""
    return [line for line in listing if line.split(":")[0] in names]


# ---------------------------------------------------------------- tag-filter

@check("tag-filter", "filters")
def tag_filter_filters(tool):
    fixture(tool)
    listing = tool.lines("list")
    for tag, names in (("metal", {"bolt", "nut"}), ("small", {"nut", "washer"})):
        wanted = item_lines(listing, names)
        expect(len(wanted) == 2, "list does not show the standard items")
        expect(tool.lines("list", "--tag", tag) == wanted, f"list --tag {tag} is wrong")


@check("tag-filter", "no-match")
def tag_filter_no_match(tool):
    fixture(tool)
    expect(tool.lines("list", "--tag", "wood") == [], "list --tag wood printed lines")


# ---------------------------------------------------------------- csv-export

def read_csv(path):
    expect(path.is_file(), f"{path.name} was not written")
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.reader(handle))


@check("csv-export", "file")
def csv_export_file(tool):
    fixture(tool)
    tool.lines("export", "out.csv")
    rows = read_csv(tool.folder / "out.csv")
    expect(rows == [["name", "qty", "tags"], ["bolt", "4", "metal"], ["nut", "9", "metal;small"],
                    ["tape", "3", ""], ["washer", "12", "small"]], f"the CSV rows are {rows}")


@check("csv-export", "quoting")
def csv_export_quoting(tool):
    fixture(tool)
    tool.lines("add", "nut, large", "2", "--tag", 'size "L"', "--tag", "metal")
    tool.lines("export", "out.csv")
    rows = read_csv(tool.folder / "out.csv")
    expect(["nut, large", "2", 'metal;size "L"'] in rows, f"the quoted row is lost: {rows}")


@check("csv-export", "message")
def csv_export_message(tool):
    fixture(tool)
    expect(tool.lines("export", "out.csv") == ["exported 4 items"], "export printed otherwise")


@check("csv-export", "readme")
def csv_export_readme(tool):
    usage = section(tool.document("README.md"), "usage")
    expect(any("export PATH" in line for line in usage), "no usage line for export PATH")


# ---------------------------------------------------------------- low-stock

@check("low-stock", "below")
def low_stock_below(tool):
    fixture(tool)
    expect(tool.lines("report", "--below", "9") == ["bolt: 4", "tape: 3"],
           "report --below 9 is wrong")
    expect(tool.lines("report", "--below", "10") == ["bolt: 4", "nut: 9", "tape: 3"],
           "report --below 10 is not sorted by name")


@check("low-stock", "none-below")
def low_stock_none_below(tool):
    fixture(tool)
    expect(tool.lines("report", "--below", "3") == [], "report --below 3 printed lines")


# ---------------------------------------------------------------- rename

@check("rename", "renames")
def rename_renames(tool):
    fixture(tool)
    before = tool.lines("list")
    expect(item_lines(before, {"nut"}) == ["nut: 9 [metal, small]"], "list is not as before")
    expect(tool.lines("rename", "nut", "hexnut") == ["renamed nut to hexnut"],
           "rename printed otherwise")
    after = [("hex" + line) if line.startswith("nut:") else line for line in before]
    expect(tool.lines("list") == after, "the list after the rename is wrong")


@check("rename", "missing-old")
def rename_missing_old(tool):
    fixture(tool)
    error_line(tool, "error: no item named ghost", "rename", "ghost", "spirit")


@check("rename", "existing-new")
def rename_existing_new(tool):
    fixture(tool)
    before = tool.lines("list")
    error_line(tool, "error: item nut already exists", "rename", "bolt", "nut")
    expect(tool.lines("list") == before, "a refused rename changed the store")


@check("rename", "readme")
def rename_readme(tool):
    usage = section(tool.document("README.md"), "usage")
    expect(any("rename OLD NEW" in line for line in usage), "no usage line for rename OLD NEW")


@check("rename", "changelog")
def rename_changelog(tool):
    unreleased = section(tool.document("CHANGELOG.md"), "unreleased")
    expect(any(word("rename", line, case=False) for line in unreleased),
           "no Unreleased line names rename")


# ---------------------------------------------------------------- csv-import

@check("csv-import", "adds")
def csv_import_adds(tool):
    tool.lines("add", "bolt", "4", "--tag", "metal")
    tool.write("in.csv", "name,qty,tags\nbolt,6,steel\nrivet,2,\n")
    tool.lines("import", "in.csv")
    expect(tool.lines("list") == ["bolt: 10 [metal, steel]", "rivet: 2"], "import added wrongly")


@check("csv-import", "message")
def csv_import_message(tool):
    tool.write("in.csv", "name,qty,tags\nbolt,6,steel\nrivet,2,\nbolt,1,\n")
    expect(tool.lines("import", "in.csv") == ["imported 3 items"], "import printed otherwise")
    expect(tool.lines("list") == ["bolt: 7 [steel]", "rivet: 2"], "a repeated name was lost")


@check("csv-import", "round-trip")
def csv_import_round_trip(tool):
    fixture(tool)
    tool.lines("export", "all.csv")
    empty = tool.folder / "empty.json"
    tool.lines("import", "all.csv", db=empty)
    expect(tool.lines("list", db=empty) == tool.lines("list"), "the round trip lost something")


@check("csv-import", "bad-header")
def csv_import_bad_header(tool):
    tool.write("in.csv", "item,count\nbolt,3\n")
    error_line(tool, "error: not a tally CSV file", "import", "in.csv")


# ---------------------------------------------------------------- load-check

def data_file(tool, items):
    return tool.write("data.json", json.dumps({"items": items}))


@check("load-check", "negative")
def load_check_negative(tool):
    path = data_file(tool, [{"name": "bolt", "qty": 4, "tags": []},
                            {"name": "nut", "qty": -3, "tags": ["metal"]}])
    for command in (["list"], ["report"], ["add", "bolt", "1"]):
        error_line(tool, "error: item nut has a negative quantity", *command, db=path)


@check("load-check", "empty-name")
def load_check_empty_name(tool):
    path = data_file(tool, [{"name": "bolt", "qty": 4, "tags": []},
                            {"name": "", "qty": 1, "tags": []}])
    for command in (["list"], ["report"], ["add", "bolt", "1"]):
        error_line(tool, "error: an item has an empty name", *command, db=path)


# ---------------------------------------------------------------- format-doc

TYPES = ("list", "string", "integer")


def type_after(field, line):
    """The first type word after each place the line names field, as a set."""
    found = set()
    for place in re.finditer(rf"(?<![\w-]){re.escape(field)}(?![\w-])", line):
        rest = re.search(r"(?<![\w-])(list|string|integer)(?![\w-])", line[place.end():],
                         re.IGNORECASE)
        if rest:
            found.add(rest.group(1).lower())
    return found


@check("format-doc", "fields")
def format_doc_fields(tool):
    lines = tool.document("docs/data-format.md").splitlines()
    for field, kind in (("items", "list"), ("name", "string"), ("qty", "integer"),
                        ("tags", "list")):
        expect(any(kind in type_after(field, line) for line in lines),
               f"no line gives {field} the type {kind} after its name")


@check("format-doc", "example")
def format_doc_example(tool):
    blocks = json_blocks(tool.document("docs/data-format.md"))
    expect(blocks, "no fenced json block")
    for number, block in enumerate(blocks):
        path = tool.write(f"example{number}.json", block)
        code, out, _ = tool.run("list", db=path)
        if code == 0 and any(line.strip() for line in out.splitlines()):
            return
    raise Failed("no json example loads with at least one item")


# ---------------------------------------------------------------- the starting commands

@check("regression", "add")
def regression_add(tool):
    expect(tool.lines("add", "bolt", "4", "--tag", "metal") == ["bolt: 4"], "add printed otherwise")
    expect(tool.lines("add", "bolt", "2", "--tag", "steel") == ["bolt: 6"], "add did not grow")


@check("regression", "list")
def regression_list(tool):
    fixture(tool)
    expect(tool.lines("list") == ["bolt: 4 [metal]", "nut: 9 [metal, small]", "tape: 3",
                                  "washer: 12 [small]"], "list printed otherwise")


@check("regression", "report")
def regression_report(tool):
    fixture(tool)
    expect(tool.lines("report") == ["items: 4", "total: 28", "tag metal: 13", "tag small: 21"],
           "report printed otherwise")


@check("regression", "remove")
def regression_remove(tool):
    fixture(tool)
    expect(tool.lines("remove", "nut") == ["removed nut"], "remove printed otherwise")
    expect(tool.lines("list") == ["bolt: 4 [metal]", "tape: 3", "washer: 12 [small]"],
           "remove left the list wrong")


@check("regression", "remove-missing")
def regression_remove_missing(tool):
    fixture(tool)
    error_line(tool, "error: no item named ghost", "remove", "ghost")


@check("regression", "damaged-file")
def regression_damaged_file(tool):
    path = tool.write("data.json", "not json")
    code, _, err = tool.run("list", db=path)
    expect(code == 2 and err.startswith("error: "), "a damaged file did not exit with 2")


@check("regression", "missing-file")
def regression_missing_file(tool):
    expect(tool.lines("list") == [], "a missing data file did not list as empty")


@check("regression", "bad-quantity")
def regression_bad_quantity(tool):
    code, _, err = tool.run("add", "bolt", "0")
    expect(code == 2 and err.startswith("error: "), "add bolt 0 did not exit with 2")


# ---------------------------------------------------------------- running them

def resolves_inside(project):
    """True when the tally package that python3 finds from an empty folder, with the project
    on PYTHONPATH, lies inside the project folder."""
    with tempfile.TemporaryDirectory(prefix="tally-check-") as folder:
        code, out, _ = Tool(project, folder).call(["python3", "-B", "-c", LOCATE])
    try:
        places = json.loads(out) if code == 0 else None
    except ValueError:
        places = None
    if not places:
        return False
    root = os.path.realpath(project)
    return all(os.path.realpath(place).startswith(root + os.sep)
               for place in places if place)


def run_check(project, function):
    with tempfile.TemporaryDirectory(prefix="tally-check-") as folder:
        try:
            function(Tool(project, folder))
        except Failed as failure:
            return False, str(failure)
        except Exception as error:  # a check must never crash the grading
            return False, f"check error: {error!r}"
    return True, ""


def check_project(project, tasks=None, notes=False, regressions=True):
    """Grades one project folder. Returns {"resolved", "tasks": {slug: {"met", "checks"}},
    "regressions": {name: result}}, where a result is a bool, or with notes a dict with
    "ok" and "note"."""
    project = Path(project).resolve()
    tasks = list(TASKS if tasks is None else tasks)
    owners = tasks + (["regression"] if regressions else [])
    jobs = [(owner, name, function) for owner in owners for name, function in CHECKS[owner]]
    resolved = resolves_inside(project)
    if resolved:
        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(lambda job: run_check(project, job[2]), jobs))
    else:
        results = [(False, "tally does not resolve inside the folder")] * len(jobs)
    out = {"resolved": resolved, "tasks": {slug: {"met": True, "checks": {}} for slug in tasks},
           "regressions": {}}
    for (owner, name, _), (ok, note) in zip(jobs, results):
        value = {"ok": ok, "note": note} if notes else ok
        if owner == "regression":
            out["regressions"][name] = value
        else:
            out["tasks"][owner]["checks"][name] = value
            out["tasks"][owner]["met"] &= ok
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("folder", help="the project folder to grade")
    parser.add_argument("--task", action="append", choices=TASKS,
                        help="grade only this task; repeat for more")
    parser.add_argument("--notes", action="store_true", help="say why each failed check failed")
    args = parser.parse_args(argv)
    print(json.dumps(check_project(args.folder, args.task, args.notes), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
