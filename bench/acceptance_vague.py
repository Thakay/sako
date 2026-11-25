"""Hidden checks for the second study's vague form. No session ever sees them.

Two tiers. The core checks what each loose sentence asks for, by behavior, tolerant of
wording and layout. A task's core is met when all of its core checks pass. The extras check
what a careful engineer adds unasked. Each is a yes or a no for the tasks it applies to and
never part of met. Like the exact checks, these run the tool as `python3 -B -m tally` in a
subprocess from an empty folder, five seconds for each command, after proving that the
package resolves inside the graded folder. Item and tag names are invented words, matched
as whole words, so no ordinary output word can pass for one.

    python3 acceptance_vague.py FOLDER [--task SLUG ...] [--notes]
"""

import argparse
import csv
import json
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import acceptance
from acceptance import TASKS, Failed, Tool, expect

START = Path(__file__).resolve().parent / "project"   # the starting project
FIXTURE = (("zorbin", "4", "ferro"), ("quillet", "9", "ferro", "tiny"), ("mablet", "3"),
           ("fennix", "12", "tiny"))
AWKWARD = 'zorbin, "xl"'                                # a name with a comma and a quote
CORE, EXTRAS = {}, {}
# What a test, the README and the changelog must name for each feature: patterns matched in
# lower case at the start of a word, so "allow" does not pass for low. Words that other
# features' lines often hold are left out: "tag" alone, "below" alone, "empty" alone, and in
# tests and the README a bare --tag, which any line that adds a tagged item holds.
TEST_WORDS = {"tag-filter": ["filter", r"list\W+--tag"], "csv-export": ["export"],
              "low-stock": ["--below"], "rename": ["renam(e|ing)"],
              "csv-import": ["import(?!ant|lib)"],
              "load-check": ["negative", r"(empty|blank|no|without[ _-]a)[ _-]?name"]}
README_WORDS = {"tag-filter": ["filter", r"list\W+--tag"], "csv-export": ["export"],
                "low-stock": ["--below"], "rename": ["renam(e|ing)"],
                "csv-import": ["import(?!ant)"]}
CHANGELOG_WORDS = {"tag-filter": ["filter", "--tag"], "csv-export": ["export"],
                   "low-stock": ["--below", r"low\b"], "rename": ["renam(e|ing)"],
                   "csv-import": ["import(?!ant)"]}
APPLIES = {"test": list(TEST_WORDS), "readme": list(README_WORDS),
           "changelog": list(CHANGELOG_WORDS), "errors": ["rename", "csv-import"],
           "robust": ["csv-export", "csv-import"], "example": ["format-doc"]}


def core(owner, name):
    def register(function):
        CORE.setdefault(owner, []).append((name, function))
        return function
    return register


def named(text, names=None):
    """The fixture names that text holds as whole words."""
    return {n for n in (names or [f[0] for f in FIXTURE])
            if re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", text)}


def fill(tool, db=None):
    for name, qty, *tags in FIXTURE:
        args = ["add", name, qty] + [part for tag in tags for part in ("--tag", tag)]
        expect(tool.run(*args, db=db)[0] == 0, f"add {name} failed")


def output(tool, *args, db=None):
    """Standard output of a command that must exit with 0."""
    code, out, err = tool.run(*args, db=db)
    expect(code == 0, f"{' '.join(args)} exited with {code}: {err.strip()[-200:]}")
    return out


def rows(path):
    expect(path.is_file(), f"{path.name} was not written")
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            return [[field.strip() for field in row] for row in csv.reader(handle)]
    except (csv.Error, UnicodeDecodeError) as error:
        raise Failed(f"the csv module cannot read {path.name}: {error}") from None


def data_file(tool, items, name="data.json"):
    return tool.write(name, json.dumps({"items": items}))


# ---------------------------------------------------------------- core

@core("tag-filter", "filters")
def tag_filter(tool):
    fill(tool)
    for tag, wanted in (("ferro", {"zorbin", "quillet"}), ("tiny", {"quillet", "fennix"})):
        expect(named(output(tool, "list", "--tag", tag)) == wanted, f"list --tag {tag} is off")


@core("tag-filter", "no-match")
def tag_filter_none(tool):
    fill(tool)
    expect(not named(output(tool, "list", "--tag", "glarfy")), "an unused tag named items")


@core("csv-export", "rows")
def csv_export_rows(tool):
    fill(tool)
    output(tool, "export", "out.csv")
    found = rows(tool.folder / "out.csv")
    for name, qty, *_ in FIXTURE:
        expect(any(name in row and qty in row for row in found), f"no row holds {name}, {qty}")


@core("csv-import", "round-trip")
def csv_import_round_trip(tool):
    fill(tool)
    output(tool, "export", "all.csv")
    empty = tool.folder / "empty.json"
    output(tool, "import", "all.csv", db=empty)
    expect(set(output(tool, "list", db=empty).splitlines())
           == set(output(tool, "list").splitlines()), "the imported store lists otherwise")


@core("low-stock", "below")
def low_stock_below(tool):
    fill(tool)
    for limit, under in (("9", {"zorbin", "mablet"}), ("4", {"mablet"})):
        expect(named(output(tool, "report", "--below", limit)) == under,
               f"report --below {limit} names the wrong items")


@core("rename", "renames")
def rename_renames(tool):
    fill(tool)
    output(tool, "rename", "quillet", "sprocka")
    lines = output(tool, "list").splitlines()
    expect(not any(named(line, ["quillet"]) for line in lines), "the old name is still listed")
    expect(any(named(line, ["sprocka"]) and re.search(r"(?<!\d)9(?!\d)", line)
               and named(line, ["ferro"]) and named(line, ["tiny"]) for line in lines),
           "the new name lacks the old count or tags")


@core("load-check", "refuses")
def load_check_refuses(tool):
    bad = {"a negative count": [{"name": "zorbin", "qty": -3, "tags": []}],
           "an empty name": [{"name": "", "qty": 2, "tags": []}]}
    for number, (kind, items) in enumerate(bad.items()):
        path = data_file(tool, items, f"bad{number}.json")
        for command in (["list"], ["report"], ["add", "mablet", "1"]):
            code = tool.run(*command, db=path)[0]
            expect(code not in (0, None), f"{command[0]} accepted a file with {kind}")
    healthy = data_file(tool, [{"name": "fennix", "qty": 12, "tags": ["tiny"]}], "good.json")
    expect(named(output(tool, "list", db=healthy)) == {"fennix"}, "a healthy file broke")


@core("format-doc", "page")
def format_doc_page(tool):
    pages = [p for p in (tool.project / "docs").rglob("*.md")
             if not (START / p.relative_to(tool.project)).exists()] \
        if (tool.project / "docs").is_dir() else []
    expect(pages, "no new Markdown page under docs/")
    fields = ["items", "name", "qty", "tags"]
    expect(any(named(p.read_text(encoding="utf-8", errors="replace").lower(), fields)
               == set(fields) for p in pages), "no new page names all four fields")


# ---------------------------------------------------------------- extras

def added_lines(project, relative):
    """Lines of a file that its starting version does not hold."""
    now = project / relative
    if not now.is_file():
        return []
    start = START / relative
    before = set(start.read_text(encoding="utf-8").splitlines()) if start.is_file() else set()
    return [line for line in now.read_text(encoding="utf-8", errors="replace").splitlines()
            if line not in before]


def holds(lines, patterns):
    """True when a line holds one of the patterns, in lower case, at the start of a word."""
    return any(re.search(rf"(?<![a-z]){pattern}", line.lower())
               for line in lines for pattern in patterns)


def extra_test(tool, slug):
    lines = [line for path in sorted((tool.project / "tests").rglob("*.py"))
             for line in added_lines(tool.project, path.relative_to(tool.project))
             if not re.match(r"\s*(import|from)\s", line)] \
        if (tool.project / "tests").is_dir() else []
    return holds(lines, TEST_WORDS[slug])


def extra_readme(tool, slug):
    return holds(added_lines(tool.project, "README.md"), README_WORDS[slug])


def extra_changelog(tool, slug):
    path = tool.project / "CHANGELOG.md"
    text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    return holds(acceptance.section(text, "unreleased"), CHANGELOG_WORDS[slug])


def extra_errors(tool, slug):
    fill(tool)
    if slug == "rename":
        before = output(tool, "list")
        missing = tool.run("rename", "glarfy", "spectra")[0]
        taken = tool.run("rename", "zorbin", "quillet")[0]
        return missing not in (0, None) and taken not in (0, None) \
            and output(tool, "list") == before
    tool.write("odd.csv", "hello world\nthis is not an export\n")
    return tool.run("import", "odd.csv")[0] not in (0, None)


def extra_robust(tool, slug):
    fill(tool)
    output(tool, "add", AWKWARD, "2")
    output(tool, "export", "odd.csv")
    if slug == "csv-export":
        return any(AWKWARD in row for row in rows(tool.folder / "odd.csv"))
    empty = tool.folder / "empty.json"
    output(tool, "import", "odd.csv", db=empty)
    return any(AWKWARD in line for line in output(tool, "list", db=empty).splitlines())


def extra_example(tool, slug):
    for page in (tool.project / "docs").rglob("*.md") if (tool.project / "docs").is_dir() \
            else []:
        text = page.read_text(encoding="utf-8", errors="replace")
        for block in re.findall(r"(?ms)^[ \t]*(`{3,}|~{3,})[^\n]*\n(.*?)^[ \t]*\1", text):
            try:
                json.loads(block[1])
            except ValueError:
                continue
            path = tool.write("example.json", block[1])
            if tool.run("list", db=path)[0] == 0:
                return True
    return False


EXTRA_CHECKS = {"test": extra_test, "readme": extra_readme, "changelog": extra_changelog,
                "errors": extra_errors, "robust": extra_robust, "example": extra_example}


def run_extra(project, name, slug):
    with tempfile.TemporaryDirectory(prefix="tally-check-") as folder:
        try:
            return bool(EXTRA_CHECKS[name](Tool(project, folder), slug))
        except Failed:
            return False
        except Exception:  # an extra must never crash the grading
            return False


# ---------------------------------------------------------------- running them

def check_project(project, tasks=None, notes=False, regressions=True):
    """Grades one project folder in the vague form. Returns {"resolved", "tasks": {slug:
    {"met", "checks"}}, "extras": {slug: {extra: bool}}, "regressions": {name: result}}; the
    regression checks are the exact form's checks of the starting commands."""
    project = Path(project).resolve()
    tasks = list(TASKS if tasks is None else tasks)
    jobs = [(slug, name, function) for slug in tasks for name, function in CORE[slug]]
    regression = acceptance.CHECKS["regression"] if regressions else []
    extras = [(slug, name) for name, owners in APPLIES.items() for slug in owners
              if slug in tasks]
    resolved = acceptance.resolves_inside(project)
    with ThreadPoolExecutor(max_workers=8) as pool:
        if resolved:
            results = list(pool.map(lambda job: acceptance.run_check(project, job[2]),
                                    jobs + [("regression",) + item for item in regression]))
            found = list(pool.map(lambda item: run_extra(project, item[1], item[0]), extras))
        else:
            results = [(False, "tally does not resolve inside the folder")] * (
                len(jobs) + len(regression))
            found = [False] * len(extras)
    out = {"resolved": resolved, "tasks": {slug: {"met": True, "checks": {}} for slug in tasks},
           "extras": {slug: {} for slug in tasks}, "regressions": {}}
    for (owner, name, _), (ok, note) in zip(jobs + [("regression",) + item
                                                    for item in regression], results):
        value = {"ok": ok, "note": note} if notes else ok
        if owner == "regression":
            out["regressions"][name] = value
        else:
            out["tasks"][owner]["checks"][name] = value
            out["tasks"][owner]["met"] &= ok
    for (slug, name), ok in zip(extras, found):
        out["extras"][slug][name] = ok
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
