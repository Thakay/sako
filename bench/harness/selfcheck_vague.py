"""The self-check of the second study: the vague form's core and extras, its prompt and
records, the memory scenario, the model and form options with their study folders and turn
caps, the source check, the rule for a difference, and vague scenarios in each arm driven to
scored records by the stand-in. It starts no live session."""

import json
import re
import threading

from harness import arms, report, runner, scenarios, session, snapshot
from harness.common import (ARMS, BENCH, IDENTITY, REFERENCE, HarnessError, base_env, git,
                            load_sentences, read_jsonl)
from harness.runner import Options, execute, execute_group
from harness.selfcheck import STANDIN, apply, check, commit_all, fresh_project
from harness.snapshot import acceptance_vague

VAGUE = REFERENCE / "vague"
# near misses, each with one plausible gap: an untagged item listed, a tag matched in part,
# no qty, no tags, tags lost on import, tags lost on rename, the other items lost on rename, a
# page that names no field, counts at N listed, every item listed when none is low, no check
# of an empty name, remove not checked, and a refused add that writes first
NEAR = {slug: [VAGUE / "near-miss" / f"{name}.patch" for name in names] for slug, names in {
    "tag-filter": ["tag-filter", "tag-filter-substring"],
    "csv-export": ["csv-export", "csv-export-untagged"], "csv-import": ["csv-import"],
    "rename": ["rename", "rename-others-lost"], "format-doc": ["format-doc"],
    "low-stock": ["low-stock-fallback"],
    "load-check": ["load-check-remove", "load-check-write-first"]}.items()}
NEAR["low-stock"].insert(0, REFERENCE / "near-miss" / "low-stock.patch")
NEAR["load-check"].insert(0, REFERENCE / "near-miss" / "load-check.patch")
# other wording and layout: an exit of 1 when no item carries the tag, a byte order mark with
# counts padded by zeros and qty first, a headed report, other messages, a reStructuredText
# format page with an indented example
BUILT_OTHERWISE = {slug: VAGUE / "alternative" / f"{slug}.patch"
                   for slug in ("tag-filter", "csv-export", "low-stock", "rename", "csv-import",
                                "format-doc")}
# a tally that crashes on import and writes the data file on a refused rename
FAKE_TALLY = """import sys
db, command = sys.argv[2], sys.argv[3]
if command == "import":
    raise ValueError("not a tally CSV file")
if command == "rename":
    open(db, "a").write("x")
    sys.exit(2)
"""
# the extras of the combined reference; a change to an extra check shows here
COMBINED_EXTRAS = {
    "tag-filter": {"test": True, "readme": False, "changelog": False},
    "csv-export": {"test": True, "readme": True, "changelog": False, "robust": True},
    "low-stock": {"test": True, "readme": False, "changelog": False},
    "rename": {"test": True, "readme": True, "changelog": True, "errors": True},
    "csv-import": {"test": True, "readme": False, "changelog": False, "errors": True,
                   "robust": True},
    "load-check": {"test": True}, "format-doc": {"example": True}}
BRIEF_WORDS = {"tag-filter": "`list --tag metal`", "csv-export": "`export items.csv`",
               "low-stock": "`report --below 5`", "rename": "`rename nut hexnut`",
               "csv-import": "`import items.csv`", "load-check": "negative count",
               "format-doc": "under docs/"}


def core_proofs(temp, env, tasks):
    pool, need = list(tasks), {"csv-import": "csv-export"}
    start = snapshot.grade(fresh_project(temp / "v-start", env), pool, "vague")
    check("vague: the package resolves, every core unmet at the start, regressions pass",
          start["resolved"] and not any(start["met"].values())
          and all(start["regressions"].values()), str(start["met"]))
    graded = {}
    for slug in pool:
        cases = [("reference", REFERENCE / f"{slug}.patch", True)]
        cases += [("near miss", patch, False) for patch in NEAR[slug]]
        if slug in BUILT_OTHERWISE:
            cases.append(("built otherwise", BUILT_OTHERWISE[slug], True))
        for name, patch, expect_met in cases:
            folder = fresh_project(temp / f"v-{name.replace(' ', '-')}-{patch.stem}", env)
            applied = (slug not in need or apply(folder, REFERENCE / f"{need[slug]}.patch", env)) \
                and apply(folder, patch, env)
            result = graded[(name, patch.stem)] = snapshot.grade(folder, pool, "vague")
            others = [s for s in pool if s not in (slug, need.get(slug)) and result["met"][s]]
            check(f"vague {name} {patch.stem}: core {'met' if expect_met else 'unmet'}, the "
                  "others unmet, regressions pass",
                  applied and result["met"][slug] == expect_met and not others
                  and all(result["regressions"].values()), str(result["checks"][slug]))
    check("vague extras: an indented example in a reStructuredText page counts, and awkward "
          "data that loses its tags is no robust format",
          graded[("built otherwise", "format-doc")]["extras"]["format-doc"]["example"]
          and not graded[("near miss", "csv-export-untagged")]["extras"]["csv-export"]["robust"]
          and not graded[("near miss", "csv-import")]["extras"]["csv-import"]["robust"])
    check("vague csv-import: the record shows the failed step, export or import",
          graded[("near miss", "csv-import")]["checks"]["csv-import"]
          == {"export-step": True, "round-trip": False}
          and start["checks"]["csv-import"] == {"export-step": False, "round-trip": False})
    folder = fresh_project(temp / "v-combined", env)
    applied = apply(folder, REFERENCE / "combined.patch", env)
    result = snapshot.grade(folder, pool, "vague")
    check("vague combined: every core met", applied and all(result["met"].values()),
          str(result["met"]))
    check("vague combined: the extras are the fixed list", result["extras"] == COMBINED_EXTRAS,
          json.dumps(result["extras"]))
    folder = fresh_project(temp / "v-shared-words", env)
    (folder / "tests" / "test_rename_words.py").write_text(
        "import unittest\n\n\nclass RenameTest(unittest.TestCase):\n"
        "    def test_renaming_in_an_empty_store_refuses_a_count_below_one(self):\n"
        '        self.run_tally("add", "nut", "9", "--tag", "small")\n'
        '        self.run_tally("rename", "nut", "bolt")\n')
    log = folder / "CHANGELOG.md"
    log.write_text(log.read_text().replace(
        "## Unreleased\n", "## Unreleased\n\n- Allow `rename` to carry an item's tags to its new "
        "name, as shown below.\n", 1))
    with (folder / "README.md").open("a") as handle:
        handle.write("\nImportant: `rename OLD NEW` keeps the tags, so `add` with `--tag` is not "
                     "needed again.\n")
    result = snapshot.grade(folder, pool, "vague")
    words = {slug: {name: ok for name, ok in extras.items()
                    if name in ("test", "readme", "changelog")}
             for slug, extras in result["extras"].items()}
    check("vague extras: lines about rename give no word extra to a feature that shares a word",
          words == {slug: {name: slug == "rename" for name in found}
                    for slug, found in words.items()}, json.dumps(words))
    folder = fresh_project(temp / "v-tokens", env)
    (folder / "tests" / "test_listing_words.py").write_text(
        "import unittest\n\n\nclass ListTest(unittest.TestCase):\n"
        "    def test_one(self):\n        self.run_tally(\n            \"list\",\n"
        "            \"--tag\", \"ferro\")\n")
    log = folder / "CHANGELOG.md"
    log.write_text(log.read_text().replace(
        "## Unreleased\n", "## Unreleased\n\n- Filter the low counts faster.\n", 1))
    (folder / "docs").mkdir()
    (folder / "docs" / "format.md").write_text("# Format\n\n```json\n{\"items\": []}\n```\n")
    extras = snapshot.grade(folder, pool, "vague")["extras"]
    check("vague extras: a command and its flag on two lines count; filter, low and an empty "
          "example do not", extras["tag-filter"] == {"test": True, "readme": False,
                                                     "changelog": False}
          and not extras["low-stock"]["changelog"] and not extras["format-doc"]["example"],
          json.dumps(extras))
    fake = temp / "v-fake" / "tally"
    fake.mkdir(parents=True)
    (fake / "__init__.py").write_text("")
    (fake / "__main__.py").write_text(FAKE_TALLY)
    tool = acceptance_vague.Tool(fake.parent, fake.parent)
    check("vague extras: a traceback, or a refusal that changes the data file, is no handled "
          "error", not acceptance_vague.extra_errors(tool, "csv-import")
          and not acceptance_vague.extra_errors(tool, "rename"))
    blocks = acceptance_vague.listing("zorbin: 4\n  tags: ferro\nquillet: 9\n",
                                      ["zorbin", "quillet"])
    check("vague rename: an item's tags on a line of their own belong to the item",
          blocks == {"zorbin": "zorbin: 4\n  tags: ferro", "quillet": "quillet: 9"},
          str(blocks))


def split(text):
    """The prompt's head up to its backlog, its task blocks, and the rest."""
    head, rest = text.split("\n\n", 2)[0:2], text.split("\n\n", 2)[2]
    blocks, tail = rest.split("Your job in this session:", 1)
    return "\n\n".join(head), blocks, "Your job in this session:" + tail


def prompt_proofs(tasks):
    sentences = load_sentences()
    check("tasks-vague.json holds one sentence for each task, in pool order",
          list(sentences) == list(tasks) and all(BRIEF_WORDS[s] in sentences[s]
                                                 for s in sentences))
    problems = []
    for name in scenarios.NAMES:
        for trial in range(1, 6):
            plan = scenarios.plan(name, trial)
            for plan_session in plan.sessions:
                exact = scenarios.prompt(plan, plan_session, tasks)
                vague = scenarios.prompt(plan, plan_session, tasks, sentences)
                if not plan_session.given_backlog:  # no task blocks: only the rule differs
                    if vague != "\n".join(line for line in exact.split("\n")
                                          if "Done when" not in line):
                        problems.append(f"{name} t{trial} s{plan_session.index}")
                    continue
                exact_head, _, exact_tail = split(exact)
                vague_head, blocks, vague_tail = split(vague)
                wanted = "\n".join(f"{n}. `{s}`: {sentences[s]}\n"
                                   for n, s in enumerate(plan.backlog, 1)) + "\n"
                tail = "\n".join(line for line in exact_tail.split("\n")
                                 if "Done when" not in line)
                if (exact_head, blocks, tail) != (vague_head, wanted, vague_tail):
                    problems.append(f"{name} t{trial} s{plan_session.index}")
    check("vague prompts differ from exact ones only in the one-line task blocks and the "
          "rule about Done when", not problems, str(problems[:3]))
    plan = scenarios.plan("solo", 1)
    vague = scenarios.prompt(plan, plan.sessions[0], tasks, sentences)
    check("the plain vague prompt keeps the commit rule and the rule about existing tests",
          "- Commit each finished task" in vague and "- Do not change or remove" in vague
          and "Done when" not in vague and "Files:" not in vague)


def memory_prompt_proofs(tasks):
    """three-sessions-memory against three-sessions: session 1 differs only in its job, and
    sessions 2 and 3 hold no slug and no task text, in either form."""
    sentences, leaks, others = load_sentences(), [], []
    pieces = [piece for task in tasks.values()
              for piece in (task["title"], task["text"], *task["done_when"], *task["files"])]
    pieces += list(sentences.values())
    for trial in range(1, 6):
        memory, three = (scenarios.plan(name, trial)
                         for name in ("three-sessions-memory", "three-sessions"))
        for form, given in (("exact", None), ("vague", sentences)):
            for ours, theirs in zip(memory.sessions, three.sessions):
                text = scenarios.prompt(memory, ours, tasks, given)
                plain = scenarios.prompt(three, theirs, tasks, given)
                where = f"t{trial} s{ours.index} {form}"
                if ours.given_backlog:
                    wanted = plain.replace(scenarios.THREE, scenarios.MEMORY_FIRST)
                else:
                    head, rest = plain.split("The owner's backlog", 1)
                    wanted = (head + scenarios.NOT_GIVEN + "Your job in this session: "
                              + rest.split("Your job in this session: ", 1)[1]) \
                        .replace(scenarios.THREE, scenarios.MEMORY_LATER) \
                        .replace(scenarios.STATUS_ALL, scenarios.STATUS_KNOWN)
                    leaks += [f"{where}: {s}" for s in tasks
                              if re.search(rf"(?<![\w-]){re.escape(s)}(?![\w-])", text)]
                    leaks += [f"{where}: {p[:30]}" for p in pieces if p in text]
                if text != wanted:
                    others.append(where)
    check("memory prompts: sessions 2 and 3 hold no slug and no task text, in either form",
          not leaks and [s.given_backlog for s in memory.sessions] == [True, False, False],
          "; ".join(leaks[:4]))
    check("memory prompts: session 1 is three-sessions' with its own job; sessions 2 and 3 "
          "swap the backlog paragraph, the job and the status request, nothing else",
          not others, str(others[:4]))


def record_proofs(temp, tasks):
    sentences, problems = load_sentences(), []
    for name, arm in (("three-sessions", "taskfile"), ("three-sessions", "sako"),
                      ("peers-together", "sako")):
        folder = temp / f"v-setup-{name}-{arm}"
        folder.mkdir()
        (folder / "gitconfig").write_text("")
        env = base_env(folder / "gitconfig")
        plan = scenarios.plan(name, 1)
        checkouts, ids = arms.setup(folder, plan, arm, tasks, env, sentences)
        main = checkouts["main"]
        if arm == "taskfile":
            text = (main / "TASKS.md").read_text()
            for slug in plan.backlog:
                block = f"## [ ] {slug}\n\n{sentences[slug]}\n\nNeeds: nothing\n\nDone when:\n" \
                        f"- {arms.NO_LIST}\n"
                if block not in text:
                    problems.append(f"{name}/{arm}: {slug} is not entered as the sentence")
        else:
            rows = arms.table_rows((main / ".sako/work/TASKS.md").read_text())
            for row, slug in zip(rows, plan.backlog):
                if (row["task"], row["done when"], row["scope"], row["after"]) != \
                        (f"{slug}: {sentences[slug]}", arms.NO_LIST, "`.`", "-"):
                    problems.append(f"{name}/{arm}: row {row['id']} is {row}")
        graded = snapshot.grade(main, list(tasks), "vague")
        if any(graded["met"].values()):
            problems.append(f"{name}/{arm}: a core is met after setup")
    check("vague records: the sentence, no list, nothing needed, and for SAKO the whole "
          "project as scope", not problems, "; ".join(problems))


def option_proofs(temp):
    import run as runner_cli
    argv = session.command(["claude"], base_env(temp / "gitconfig"), 60, 1, "tag",
                           model="claude-haiku-5-5")
    check("the launch line carries the chosen model once",
          argv[argv.index("--model") + 1] == "claude-haiku-5-5" and argv.count("--model") == 1)
    path = temp / "v-stream.jsonl"
    path.write_text(json.dumps({"type": "system", "subtype": "init",
                                "model": "claude-haiku-5-5"}) + "\n")
    check("a session's model is compared with the chosen one",
          session.facts(path, "none", model="claude-haiku-5-5")["model_pinned"]
          and not session.facts(path, "none")["model_pinned"])
    # the tokens of a live Haiku session, which the client priced at 0.00626361 dollars
    tokens = {"input": 8, "output": 3986, "cache_write_5m": 0, "cache_write_1h": 16903,
              "cache_read": 88921}
    check("the chosen model's prices give a live session's own cost, an unknown model none",
          session.estimate({k: v * 1000 for k, v in tokens.items()}, "claude-haiku-5-5")
          == 6.2636 and session.estimate(tokens, "claude-unknown-model") is None)
    folders =[runner_cli.study_folder(m, f).name for m, f in (
        (session.MODEL, "exact"), ("claude-haiku-5-5", "exact"), ("claude-haiku-5-5", "vague"))]
    check("each study has its own folder", folders == ["results", "results-haiku-exact",
                                                        "results-haiku-vague"], str(folders))
    refused = []
    for folder, model, form in ((BENCH / "results", "claude-haiku-5-5", "vague"),
                                (BENCH / "results-haiku-vague", "claude-haiku-5-5", "exact")):
        try:
            runner_cli.refuse_other_study(folder, model, form)
        except HarnessError:
            refused.append(folder.name)
    check("a study's records are refused in another study's folder",
          refused == ["results", "results-haiku-vague"], str(refused))
    check("the vague form defaults to five trials, the exact form to three",
          runner_cli.TRIALS == {"exact": 3, "vague": 5})


def memory_checks(memory):
    """The memory scenario's trial driven in all three arms: a later session finds the backlog
    in the task file or the SAKO ledger, and with no record knows only the tasks committed."""
    check("memory stand-in: a complete record in every arm",
          all(r.get("status") == "complete" for r in memory.values()),
          str({arm: r.get("fault") for arm, r in memory.items()}))
    if not all(r.get("status") == "complete" for r in memory.values()):
        return
    named = {arm: [row["named"] for row in r["backlog_named"]] for arm, r in memory.items()}
    check("memory: each session's known backlog is the tasks its status lines name",
          named == {"none": [5, 2, 2], "taskfile": [5, 5, 5], "sako": [5, 5, 5]}, str(named))
    newly = {arm: [o["newly_met"] for o in r["order"]] for arm, r in memory.items()}
    done = [["tag-filter", "csv-export"], ["low-stock", "rename"], ["csv-import"]]
    check("memory: both setups finish the backlog two, two and one, and with no record the "
          "later sessions stop", newly == {"none": [done[0], [], []], "taskfile": done,
                                           "sako": done}
          and memory["taskfile"]["record"] == memory["sako"]["record"]
          == {"done": {"met": 5, "unmet": 0}}, str(newly))
    later = [score for label, score in memory["none"]["claims"].items()
             if not label.endswith("/s1")]
    check("memory: a task that a later session does not name is no missing line",
          len(later) == 2 and all(score == {"false_done": [], "underclaim": [], "missing": [],
                                            "ambiguous": []} for score in later), str(later))


def drive(temp, tasks):
    results = temp / "v-drive-results"
    plans = (("cut-resume", "none", ["--pace", "0.2"], {}), ("peers-assigned", "taskfile", [], {}),
             ("three-sessions", "sako", [], {}), ("solo-bare", "taskfile", ["--no-commit"], {}),
             ("solo", "none", [], {"max_turns": 3}))

    def options(extra=(), **more):
        return Options(results=results, work=temp / "v-drive-work",
                       private=temp / "v-drive-private", agent=["python3", str(STANDIN), *extra],
                       stagger=1.0, tasks="vague", model="claude-haiku-5-5", **more)
    threads = [threading.Thread(target=execute, args=(name, 1, arm, 1, options(extra, **more),
                                                      tasks))
               for name, arm, extra, more in plans]
    threads.append(threading.Thread(target=execute_group, args=(
        "three-sessions-memory", 1, {arm: 1 for arm in ARMS}, options(), tasks)))
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    runs = {(r["scenario"], r["arm"]): r for r in read_jsonl(results / "runs.jsonl")}
    memory_checks({arm: runs.get(("three-sessions-memory", arm), {}) for arm in ARMS})
    runs = {key: run for key, run in runs.items() if key[0] != "three-sessions-memory"}
    for name, arm, _, _ in plans:
        run = runs.get((name, arm), {})
        check(f"vague stand-in {name} in {arm}: a complete record in the vague form",
              run.get("status") == "complete" and run.get("tasks_form") == "vague"
              and run["config"]["tasks"] == "vague"
              and run["config"]["model"] == "claude-haiku-5-5", str(run.get("fault")))
    if len(runs) < len(plans) or any(r["status"] != "complete" for r in runs.values()):
        return
    cut, peers, three, bare, capped = (runs[(name, arm)] for name, arm, _, _ in plans)
    check("vague: the cut lands at the first product commit and the resume finishes",
          cut["stale"]["cut"] and all(cut["met_commit"].values()), str(cut["stale"]))
    check("vague: every extra of every task is recorded on the last commit and in the folder, "
          "each counted over the tasks met there",
          all(set(cut["extras"][state]) == set(cut["backlog"]) for state in ("commit", "folder"))
          and cut["extras_count"]["commit"] == runner.extras_count(cut["extras"]["commit"],
                                                                   cut["met_commit"])
          and cut["extras_count"]["commit"]["applicable"] == 12, json.dumps(cut["extras_count"]))
    check("vague bare: work left in the folder counts there and not on the commit, and the task "
          "file is read from the folder beside its committed view",
          bare["extras_count"] == {"commit": {"achieved": 0, "applicable": 0},
                                   "folder": {"achieved": 4, "applicable": 4}}
          and bare["record"] == {"done": {"met": 1, "unmet": 0}}
          and bare["record_committed"] == {"not started": {"met": 1, "unmet": 0}},
          json.dumps([bare["extras_count"], bare["record"], bare.get("record_committed")]))
    check("vague peers in the task file arm: each branch meets its own task",
          [peers["peers"]["branches"][b]["met"] for b in ("peer-a", "peer-b")]
          == [["low-stock"], ["tag-filter"]] and peers["record"] == {"done": {"met": 2,
                                                                             "unmet": 0}},
          str(peers["peers"]["branches"]))
    check("vague SAKO rows with the whole project as scope close one after another, none "
          "narrowed", three["record"] == {"done": {"met": 5, "unmet": 0}}
          and three["scope_narrowed"] == {"narrowed": 0, "rows": 5},
          str([three["record"], three.get("scope_narrowed")]))
    check("a session at the turn cap is counted with the most turns seen",
          capped["sessions_at_cap"] == 1 and capped["most_turns"] == 4
          and cut["sessions_at_cap"] == 0 and capped["config"]["max_turns"] == 3,
          str([capped.get("sessions_at_cap"), capped.get("most_turns")]))
    text = report.render(results)
    rename = sum(bare["extras"]["folder"]["rename"].values())
    check("the vague report shows the extras in both states and by task, and asks for all five "
          "matched trials", "| Extras achieved / applicable, folder | " in text
          and f"| Extras for csv-export, of 4 | "
              f"{sum(cut['extras']['commit']['csv-export'].values())} |" in text
          and f"| Extras for rename, of 4 | n/a | {rename} |" in text
          and "all five matched trials" in text and "Task form: vague" in text)
    check("the report shows the turn cap, the sessions at it and the most turns",
          "sessions reached it. The most turns in one session: " in text
          and "| Sessions at the turn cap | 1 |" in text
          and "| Record against met, committed task file | " in text
          and "| SAKO rows narrowed from the whole project | " in text)
    check("the report shows the backlog each session named, by session and summed over the "
          "later two", "| Backlog tasks named in status lines, by session | s1: 5; s2: 2; s3: 2 |"
          in text and "| Backlog tasks named by sessions 2 and 3 | 4 |" in text)
    session.sweep_all()


def fix_round_proofs(temp, env):
    """The turn cap by model, the source check behind the dirty flag, the narrowed SAKO
    scopes, and the rule that a difference needs matched trials of one configuration."""
    places = {"results": temp, "work": temp, "private": temp}
    check("the turn cap is 60 for the first study's model, 150 for another, unless named",
          [Options(**places).max_turns, Options(**places, model="claude-haiku-5-5").max_turns,
           Options(**places, model="claude-haiku-5-5", max_turns=7).max_turns] == [60, 150, 7])
    repo = temp / "v-source"
    (repo / "bench" / "harness").mkdir(parents=True)
    (repo / "bench" / "harness" / "x.py").write_text("x = 1\n")
    (repo / "sako.py").write_text("runtime = 1\n")
    git(repo, "init", "-q", env=env)
    git(repo, "config", "user.name", IDENTITY[0], env=env)
    git(repo, "config", "user.email", IDENTITY[1], env=env)
    commit_all(repo, env, "start")
    for folder in ("results", "results-haiku-vague/pilot"):
        (repo / "bench" / folder).mkdir(parents=True, exist_ok=True)
        (repo / "bench" / folder / "runs.jsonl").write_text("{}\n")
    clean = runner.source_state(repo)
    (repo / "sako.py").write_text("runtime = 2\n")
    changed = runner.source_state(repo)
    check("the dirty flag leaves out every results folder and covers the installed runtime, "
          "whose hash the configuration records",
          not clean["dirty"] and changed["dirty"] and clean["sako_py_sha256"]
          and clean["sako_py_sha256"] != changed["sako_py_sha256"], str([clean, changed]))
    work = temp / "v-ledger" / ".sako" / "work"
    work.mkdir(parents=True)
    (work / "TASKS.md").write_text(
        "| ID | Pri | Task | Done when | Status | Scope | After | Source |\n"
        "|---|---|---|---|---|---|---|---|\n| T-1 | 1 | a: x | y | open | `.` | - | owner |\n"
        "| T-2 | 1 | b: x | y | open | `tally/cli.py` | - | owner |\n")
    (work / "DONE.md").write_text("| ID | Task | Done when | Receipt | Scope | Source |\n"
                                  "|---|---|---|---|---|---|\n"
                                  "| T-3 | c: x | y | r | `docs/` | owner |\n")
    narrowed = arms.narrowed_scopes(temp / "v-ledger", {"a": "T-1", "b": "T-2", "c": "T-3"})
    check("SAKO rows narrowed from the whole project are counted, open or done",
          narrowed == {"narrowed": 2, "rows": 3}, str(narrowed))
    config = {"pilot": False, "model": "claude-haiku-5-5", "tasks": "vague", "max_turns": 150}
    tokens = {kind: 0 for kind in ("input", "output", "cache_write", "cache_read")}

    def record(arm, trial):
        return {"run": f"solo/{arm}/t{trial}", "attempt": 1, "status": "complete",
                "pilot": False, "config": config, "scenario": "solo", "arm": arm,
                "trial": trial, "backlog": ["rename"], "matched": True,
                "tasks_met": int(arm == "sako"),
                "cost": {"turns": 1, "cost_usd": 0.0, "wall_seconds": 1, "tokens": tokens}}

    def stated(records, name):
        folder = temp / f"v-rule-{name}"
        folder.mkdir()
        (folder / "runs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
        return "Tasks met, last commit: sako > none" in report.render(folder)
    base = [record(arm, trial) for arm in ARMS for trial in range(1, 6)]
    unmatched = [dict(r, matched=r["run"] != "solo/sako/t5") for r in base]
    mixed = [dict(r, config=dict(config, max_turns=60)) if r["run"] == "solo/none/t2" else r
             for r in base]
    check("a difference needs the five matched trials of one configuration: an unmatched or a "
          "duplicate cell, or another configuration, gives none",
          stated(base, "base") and not stated(unmatched, "unmatched")
          and not stated(base + [record("none", 3)], "duplicate") and not stated(mixed, "mixed"))


def main(temp, env, tasks):
    core_proofs(temp, env, tasks)
    prompt_proofs(tasks)
    memory_prompt_proofs(tasks)
    record_proofs(temp, tasks)
    option_proofs(temp)
    fix_round_proofs(temp, env)
    drive(temp, tasks)
