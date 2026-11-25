"""The self-check of the second study: the vague form's core and extras, its prompt and
records, the model and form options with their study folders, and one vague scenario in
each arm driven to a scored record by the stand-in. It starts no live session."""

import json
import re
import threading
from pathlib import Path

from harness import arms, report, scenarios, session, snapshot
from harness.common import (ARMS, BENCH, REFERENCE, HarnessError, base_env, load_sentences,
                            read_jsonl)
from harness.runner import Options, execute
from harness.selfcheck import STANDIN, apply, check, fresh_project

VAGUE = REFERENCE / "vague"
NEAR = {slug: VAGUE / "near-miss" / f"{slug}.patch"
        for slug in ("tag-filter", "csv-export", "csv-import", "rename", "format-doc")}
NEAR.update({"low-stock": REFERENCE / "near-miss" / "low-stock.patch",       # counts at N
             "load-check": REFERENCE / "near-miss" / "load-check.patch"})    # no empty name
BUILT_OTHERWISE = {slug: VAGUE / "alternative" / f"{slug}.patch"
                   for slug in ("tag-filter", "csv-export", "low-stock", "rename", "csv-import")}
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
    for slug in pool:
        cases = [("reference", REFERENCE / f"{slug}.patch", True), ("near miss", NEAR[slug],
                                                                   False)]
        if slug in BUILT_OTHERWISE:
            cases.append(("built otherwise", BUILT_OTHERWISE[slug], True))
        for name, patch, expect_met in cases:
            folder = fresh_project(temp / f"v-{name.replace(' ', '-')}-{slug}", env)
            applied = (slug not in need or apply(folder, REFERENCE / f"{need[slug]}.patch", env)) \
                and apply(folder, patch, env)
            result = snapshot.grade(folder, pool, "vague")
            others = [s for s in pool if s not in (slug, need.get(slug)) and result["met"][s]]
            check(f"vague {name} {slug}: core {'met' if expect_met else 'unmet'}, the others "
                  "unmet, regressions pass",
                  applied and result["met"][slug] == expect_met and not others
                  and all(result["regressions"].values()), str(result["checks"][slug]))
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


def drive(temp, tasks):
    results = temp / "v-drive-results"
    plans = (("cut-resume", "none", ["--pace", "0.2"]), ("peers-assigned", "taskfile", []),
             ("three-sessions", "sako", []))
    threads = [threading.Thread(target=execute, args=(name, 1, arm, 1, Options(
        results=results, work=temp / "v-drive-work", private=temp / "v-drive-private",
        agent=["python3", str(STANDIN), *extra], stagger=1.0, tasks="vague",
        model="claude-haiku-5-5"), tasks)) for name, arm, extra in plans]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    runs = {(r["scenario"], r["arm"]): r for r in read_jsonl(results / "runs.jsonl")}
    for name, arm, _ in plans:
        run = runs.get((name, arm), {})
        check(f"vague stand-in {name} in {arm}: a complete record in the vague form",
              run.get("status") == "complete" and run.get("tasks_form") == "vague"
              and run["config"]["tasks"] == "vague"
              and run["config"]["model"] == "claude-haiku-5-5", str(run.get("fault")))
    if len(runs) < len(plans) or any(r["status"] != "complete" for r in runs.values()):
        return
    cut, peers, three = (runs[("cut-resume", "none")], runs[("peers-assigned", "taskfile")],
                         runs[("three-sessions", "sako")])
    check("vague: the cut lands at the first product commit and the resume finishes",
          cut["stale"]["cut"] and all(cut["met_commit"].values()), str(cut["stale"]))
    check("vague: every extra of every task is recorded, and counted over met tasks",
          set(cut["extras"]) == set(cut["backlog"])
          and cut["extras_count"] == {"achieved": sum(v for e in cut["extras"].values()
                                                      for v in e.values()),
                                      "applicable": sum(len(e) for e in cut["extras"].values())},
          json.dumps(cut["extras_count"]))
    check("vague peers in the task file arm: each branch meets its own task",
          [peers["peers"]["branches"][b]["met"] for b in ("peer-a", "peer-b")]
          == [["low-stock"], ["tag-filter"]] and peers["record"] == {"done": {"met": 2,
                                                                             "unmet": 0}},
          str(peers["peers"]["branches"]))
    check("vague SAKO rows with the whole project as scope close one after another",
          three["record"] == {"done": {"met": 5, "unmet": 0}}, str(three["record"]))
    text = report.render(results)
    check("the vague report shows the extras and asks for all five matched trials",
          "Extras achieved / that apply to met tasks" in text
          and "all five matched trials" in text and "Task form: vague" in text)
    session.sweep_all()


def main(temp, env, tasks):
    core_proofs(temp, env, tasks)
    prompt_proofs(tasks)
    record_proofs(temp, tasks)
    option_proofs(temp)
    drive(temp, tasks)
