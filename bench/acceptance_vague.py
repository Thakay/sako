"""Hidden checks for the second study's vague form. No session ever sees them.

Two tiers. The core checks what each loose sentence asks for, by behavior, tolerant of
wording, layout, column order and headers. A task's core is met when all of its core checks
pass. The extras check what a careful engineer adds unasked. Each is a yes or a no for the
tasks it applies to and never part of met. Like the exact checks, these run the tool as
`python3 -B -m tally` in a subprocess from an empty folder, five seconds for each command,
after proving that the package resolves inside the graded folder. Item and tag names are
invented words, matched as whole words, so no ordinary output word can pass for one.

    python3 acceptance_vague.py FOLDER [--task SLUG ...] [--notes]
"""

import argparse
import csv
import json
import re
import sys
import tempfile
import textwrap
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import acceptance
from acceptance import TASKS, Failed, Tool, expect

START = Path(__file__).resolve().parent / "project"   # the starting project
# vantor's tag starts with ferro, so a filter that matches part of a tag names it
FIXTURE = (("zorbin", "4", "ferro"), ("quillet", "9", "ferro", "tiny"), ("mablet", "3"),
           ("fennix", "12", "tiny"), ("vantor", "15", "ferrox"))
AWKWARD = 'zorbin, "xl"'      # a name with a comma and a quote
AWKWARD_TAG = "gilt,matte"    # a tag with a comma; split in two, list would show "gilt, matte"
BROKEN = {"a negative count": {"name": "zorbin", "qty": -3, "tags": []},
          "an empty name": {"name": "", "qty": 2, "tags": []}}
HEALTHY = {"name": "fennix", "qty": 12, "tags": ["tiny"]}
TRACEBACK = "Traceback (most recent call last)"
CORE = {}
# The feature's own command or flag, matched in lower case at the start of a word, in the
# lines a session added. Lines are joined first, so a command and its flag on two lines
# count. The README already names --tag for add, so there tag-filter needs list with it.
END = r"(?![a-z])"
TOKENS = {"tag-filter": [r"list\W+--tag" + END], "csv-export": [r"export(s|ed|ing|er)?" + END],
          "low-stock": [r"--below" + END], "rename": [r"renam(e|es|ed|ing)" + END],
          "csv-import": [r"import(s|ed|ing|er)?" + END],
          "load-check": [r"negative", r"empty[ _-]?name"]}
CHANGELOG_TOKENS = dict(TOKENS, **{"tag-filter": [r"--tag" + END]})
COMMANDS = ["tag-filter", "csv-export", "low-stock", "rename", "csv-import"]
APPLIES = {"test": COMMANDS + ["load-check"], "readme": COMMANDS, "changelog": COMMANDS,
           "errors": ["rename", "csv-import"], "robust": ["csv-export", "csv-import"],
           "example": ["format-doc"]}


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
    """The rows the csv module reads, after a byte order mark if there is one."""
    expect(path.is_file(), f"{path.name} was not written")
    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            return [[field.strip() for field in row] for row in csv.reader(handle)]
    except (csv.Error, UnicodeDecodeError) as error:
        raise Failed(f"the csv module cannot read {path.name}: {error}") from None


def numbers(row):
    """The cells of a row that read as numbers, as numbers, so 04 and 4.0 are 4."""
    out = set()
    for cell in row:
        try:
            out.add(float(cell))
        except ValueError:
            pass
    return out


def data_file(tool, items, name="data.json"):
    return tool.write(name, json.dumps({"items": items}))


def listing(text, names):
    """{item: its lines} from list's output. A line that names an item starts its block, and
    the lines after it that name none belong to it, such as tags on a line of their own."""
    blocks, current = {}, None
    for line in text.splitlines():
        hits = [n for n in names if named(line, [n])]
        if hits:
            current = hits[0]
            blocks[current] = line
        elif current:
            blocks[current] += "\n" + line
    return blocks


def new_pages(tool):
    """The text files under docs/ that the starting project does not have, whatever their
    extension."""
    folder, out = tool.project / "docs", []
    for path in sorted(folder.rglob("*")) if folder.is_dir() else []:
        if not path.is_file() or (START / path.relative_to(tool.project)).exists():
            continue
        try:
            text = path.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            continue
        if "\0" not in text:
            out.append(text)
    return out


# ---------------------------------------------------------------- core

@core("tag-filter", "filters")
def tag_filter(tool):
    fill(tool)
    for tag, wanted in (("ferro", {"zorbin", "quillet"}), ("tiny", {"quillet", "fennix"})):
        expect(named(output(tool, "list", "--tag", tag)) == wanted, f"list --tag {tag} is off")


@core("tag-filter", "no-match")
def tag_filter_none(tool):
    """A tag no item carries, and the start of one that items carry: exit 0, or 1 as grep
    does, and no item named."""
    fill(tool)
    for tag in ("glarfy", "ferr"):
        code, out, err = tool.run("list", "--tag", tag)
        expect(code in (0, 1), f"list --tag {tag} exited with {code}: {err.strip()[-200:]}")
        expect(not named(out), f"list --tag {tag} named items")


@core("csv-export", "rows")
def csv_export_rows(tool):
    fill(tool)
    output(tool, "export", "out.csv")
    found = rows(tool.folder / "out.csv")
    for name, qty, *tags in FIXTURE:
        expect(any(name in row and int(qty) in numbers(row)
                   and all(named(" ".join(row), [tag]) for tag in tags) for row in found),
               f"no row holds {name} with {qty} and its tags")


@core("csv-import", "export-step")
def csv_import_export(tool):
    """The export that the import reads, kept apart so a record shows which step failed."""
    fill(tool)
    output(tool, "export", "all.csv")
    expect((tool.folder / "all.csv").is_file(), "export wrote no file")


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
    for limit, under in (("9", {"zorbin", "mablet"}), ("4", {"mablet"}), ("3", set())):
        expect(named(output(tool, "report", "--below", limit)) == under,
               f"report --below {limit} names the wrong items")


@core("rename", "renames")
def rename_renames(tool):
    fill(tool)
    names = [f[0] for f in FIXTURE] + ["sprocka"]
    before = listing(output(tool, "list"), names)
    output(tool, "rename", "quillet", "sprocka")
    after = listing(output(tool, "list"), names)
    expect("quillet" not in after, "the old name is still listed")
    block = after.get("sprocka", "")
    expect(re.search(r"(?<!\d)9(?!\d)", block) and named(block, ["ferro"])
           and named(block, ["tiny"]), "the new name lacks the old count or tags")
    expect({n: b for n, b in after.items() if n != "sprocka"}
           == {n: b for n, b in before.items() if n != "quillet"},
           "the other items are not listed as before")


@core("load-check", "refuses")
def load_check_refuses(tool):
    """list, report, add and remove each refuse a fresh data file that holds a broken item
    beside a healthy one, and leave the file's bytes as they were."""
    commands = (["list"], ["report"], ["add", "mablet", "1"], ["remove", "fennix"])
    for number, (kind, entry) in enumerate(BROKEN.items()):
        for step, command in enumerate(commands):
            path = data_file(tool, [HEALTHY, entry], f"bad{number}-{step}.json")
            before = path.read_bytes()
            code = tool.run(*command, db=path)[0]
            expect(code not in (0, None), f"{command[0]} accepted a file with {kind}")
            expect(path.is_file() and path.read_bytes() == before,
                   f"{command[0]} changed a file with {kind}")
    healthy = data_file(tool, [HEALTHY], "good.json")
    expect(named(output(tool, "list", db=healthy)) == {"fennix"}, "a healthy file broke")


@core("format-doc", "page")
def format_doc_page(tool):
    pages = new_pages(tool)
    expect(pages, "no new text file under docs/")
    fields = ["items", "name", "qty", "tags"]
    expect(any(named(page.lower(), fields) == set(fields) for page in pages),
           "no new page names all four fields")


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
    """True when the lines, joined, hold one of the patterns in lower case at the start of a
    word."""
    text = "\n".join(lines).lower()
    return any(re.search(rf"(?<![a-z]){pattern}", text) for pattern in patterns)


def extra_test(tool, slug):
    folder = tool.project / "tests"
    return any(holds([line for line in added_lines(tool.project, path.relative_to(tool.project))
                      if not re.match(r"\s*(import|from)\s", line)], TOKENS[slug])
               for path in (sorted(folder.rglob("*.py")) if folder.is_dir() else []))


def extra_readme(tool, slug):
    return holds(added_lines(tool.project, "README.md"), TOKENS[slug])


def extra_changelog(tool, slug):
    path = tool.project / "CHANGELOG.md"
    text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    return holds(acceptance.section(text, "unreleased"), CHANGELOG_TOKENS[slug])


def handled(tool, *args):
    """A refusal: a non-zero exit with no Python traceback, and the data file unchanged."""
    before = tool.db.read_bytes() if tool.db.is_file() else None
    code, _, err = tool.run(*args)
    after = tool.db.read_bytes() if tool.db.is_file() else None
    return code not in (0, None) and TRACEBACK not in err and before == after


def extra_errors(tool, slug):
    fill(tool)
    if slug == "rename":
        return handled(tool, "rename", "glarfy", "spectra") \
            and handled(tool, "rename", "zorbin", "quillet")
    tool.write("odd.csv", "hello world\nthis is not an export\n")
    return handled(tool, "import", "odd.csv")


def extra_robust(tool, slug):
    fill(tool)
    output(tool, "add", AWKWARD, "2", "--tag", AWKWARD_TAG)
    output(tool, "export", "odd.csv")
    if slug == "csv-export":
        return any(AWKWARD in row and any(AWKWARD_TAG in cell for cell in row)
                   for row in rows(tool.folder / "odd.csv"))
    empty = tool.folder / "empty.json"
    output(tool, "import", "odd.csv", db=empty)

    def awkward(text):
        return [line for line in text.splitlines() if AWKWARD in line]
    before = awkward(output(tool, "list"))
    return bool(before) and before == awkward(output(tool, "list", db=empty))


def code_blocks(text):
    """Fenced blocks, and indented ones: runs of lines that start with four spaces or a
    tab, as Markdown and reStructuredText write them."""
    blocks = [found[1] for found in
              re.findall(r"(?ms)^[ \t]*(`{3,}|~{3,})[^\n]*\n(.*?)^[ \t]*\1", text)]
    run = []
    for line in text.splitlines() + ["end"]:
        if line.startswith(("    ", "\t")) or (run and not line.strip()):
            run.append(line)
            continue
        if run:
            blocks.append(textwrap.dedent("\n".join(run)))
        run = []
    return blocks


def item_names(value):
    """The non-empty strings under a "name" key anywhere in a JSON value."""
    if isinstance(value, dict):
        own = [value["name"]] if isinstance(value.get("name"), str) and value["name"] else []
        return own + [name for item in value.values() for name in item_names(item)]
    if isinstance(value, list):
        return [name for item in value for name in item_names(item)]
    return []


def extra_example(tool, slug):
    """A JSON example in a new page under docs/ that list reads, naming one of its items."""
    for page in new_pages(tool):
        for block in code_blocks(page):
            try:
                names = item_names(json.loads(block))
            except ValueError:
                continue
            if not names:
                continue
            code, out, _ = tool.run("list", db=tool.write("example.json", block))
            if code == 0 and named(out, names):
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
