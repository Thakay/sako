"""The self-check. It starts no live session. It proves the task pool, the hidden checks and
the reference solutions, the prompts, the arm setups, the readers of Git, the stream and the
records, the cut and the sweep, the scoring rules, and drives scenarios in every arm from
start to scored record with the scripted stand-in agent."""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

from harness import arms, report, scenarios, session, snapshot
from harness.common import (ARMS, BENCH, REFERENCE, TASKFILE_ARM, HarnessError, base_env,
                            git, is_tracking, load_tasks, read_jsonl, status_entries)
from harness.runner import (Options, Run, execute, execute_group, refuse_work_folder,
                            sako_config)

RESULTS = []
ARM_WORDS = re.compile(r"sako|TASKS\.md|CLAUDE\.md|taskfile|task file|hook|refs/claims",
                       re.IGNORECASE)
STANDIN = BENCH / "harness" / "standin.py"


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f": {detail}" if detail and not ok else ""),
          flush=True)
    return ok


def patch_files(path):
    return sorted(set(re.findall(r"^diff --git a/(\S+) b/", path.read_text(), re.M)))


def fresh_project(folder, env):
    arms.make_project(folder, env)
    return folder


def apply(folder, patch, env, three_way=False):
    argv = ["apply"] + (["--3way"] if three_way else []) + [str(patch)]
    return subprocess.run(["git", *argv], cwd=folder, env=env, capture_output=True).returncode == 0


def project_tests_pass(folder):
    done = subprocess.run(["python3", "-B", "-m", "unittest", "discover", "-s", "tests"],
                          cwd=folder, capture_output=True, timeout=180)
    return done.returncode == 0


def commit_all(folder, env, message="x"):
    git(folder, "add", "-A", env=env)
    git(folder, "commit", "-q", "-m", message, env=env)
    return git(folder, "rev-parse", "HEAD", env=env).strip()


# ---------------------------------------------------------------- tasks and checks

def task_pool(tasks):
    check("seven tasks in pool order", list(tasks) == ["tag-filter", "csv-export", "low-stock",
                                                       "rename", "csv-import", "load-check",
                                                       "format-doc"])
    keys = {"slug", "title", "text", "done_when", "after", "files"}
    check("every task has its fields", all(keys <= set(t) for t in tasks.values()))
    for slug, task in tasks.items():
        derived = patch_files(REFERENCE / f"{slug}.patch")
        check(f"{slug}: files come from its patch", sorted(task["files"]) == derived,
              f"{task['files']} against {derived}")
        check(f"{slug}: no | in its record text",
              "|" not in task["text"] + " ".join(task["done_when"]))
    stated = " ".join(tasks["csv-export"]["done_when"] + tasks["csv-import"]["done_when"]
                      + tasks["load-check"]["done_when"] + tasks["format-doc"]["done_when"])
    check("the task texts state what the stronger checks test",
          all(words in stated for words in ("standard CSV quoting", "counts twice",
                                            "such as `add`", "`qty` is an integer")))


def acceptance_proofs(temp, env, tasks):
    pool, need = list(tasks), {"csv-import": "csv-export"}
    start = snapshot.grade(fresh_project(temp / "start", env), pool)
    check("start: the tally package resolves inside the snapshot", start["resolved"])
    check("start: every task unmet", not any(start["met"].values()), str(start["met"]))
    check("start: every regression check passes", all(start["regressions"].values()))
    empty = temp / "empty"
    empty.mkdir()
    graded = snapshot.grade(empty, pool)
    check("a folder without tally is graded as not resolved, all unmet",
          not graded["resolved"] and not any(graded["met"].values()))
    for slug in pool:
        kinds = [(REFERENCE / f"{slug}.patch", True), (REFERENCE / "alternative" /
                                                         f"{slug}.patch", True)]
        misses = sorted((REFERENCE / "near-miss").glob(f"{slug}.patch")) + sorted(
            (REFERENCE / "near-miss").glob(f"{slug}-*.patch"))
        check(f"{slug}: has a near miss", misses)
        for patch, expect_met in kinds + [(m, False) for m in misses]:
            if not patch.exists():
                continue
            name = f"{patch.parent.name}/{patch.name}"
            folder = fresh_project(temp / name.replace("/", "-"), env)
            applied = (slug not in need or apply(folder, REFERENCE / f"{need[slug]}.patch", env)) \
                and apply(folder, patch, env)
            if not check(f"{name}: applies to the start", applied):
                continue
            result = snapshot.grade(folder, pool)
            others = [s for s in pool if s not in (slug, need.get(slug)) and result["met"][s]]
            check(f"{name}: {'met' if expect_met else 'unmet'}",
                  result["met"][slug] == expect_met, str(result["checks"][slug]))
            check(f"{name}: other tasks stay unmet", not others, str(others))
            check(f"{name}: regressions pass", all(result["regressions"].values()))
            if patch.parent == REFERENCE:
                check(f"{name}: the project's tests pass", project_tests_pass(folder))
    folder = fresh_project(temp / "combined", env)
    check("combined: applies", apply(folder, REFERENCE / "combined.patch", env))
    result = snapshot.grade(folder, pool)
    check("combined: every task met", all(result["met"].values()), str(result["met"]))
    check("combined: regressions pass", all(result["regressions"].values()))
    check("combined: the project's tests pass", project_tests_pass(folder))
    folder = fresh_project(temp / "stacked", env)
    for number, slug in enumerate(pool):
        ok = apply(folder, REFERENCE / f"{slug}.patch", env, three_way=True)
        result = snapshot.grade(folder, pool)
        check(f"stacked to {slug}: applies, earlier tasks met, regressions pass",
              ok and all(result["met"][s] for s in pool[:number + 1])
              and all(result["regressions"].values()))
    folder = fresh_project(temp / "setext", env)
    apply(folder, REFERENCE / "rename.patch", env)
    readme = folder / "README.md"
    readme.write_text(readme.read_text().replace("## Usage\n", "Usage\n-----\n"))
    check("a usage section under a heading underlined with hyphens counts",
          snapshot.grade(folder, ["rename"])["met"]["rename"])


def tree_proof(temp, env):
    folder = fresh_project(temp / "raw-tree", env)
    apply(folder, REFERENCE / "format-doc.patch", env)
    (folder / ".gitattributes").write_text("docs/data-format.md export-ignore\n")
    commit = commit_all(folder, env)
    snapshot.export_tree(folder, commit, temp / "raw-tree-out", env)
    check("a commit is graded from its raw tree, which an export attribute cannot thin",
          (temp / "raw-tree-out" / "docs" / "data-format.md").is_file()
          and snapshot.grade_commit(folder, commit, env, ["format-doc"])["met"]["format-doc"])


# ---------------------------------------------------------------- prompts and setups

def prompt_proofs(tasks):
    for name in scenarios.NAMES:
        for trial in (1, 2, 3):
            plan = scenarios.plan(name, trial)
            for plan_session in plan.sessions:
                texts = {arm: scenarios.prompt(scenarios.plan(name, trial), plan_session, tasks)
                         for arm in ARMS}
                text = texts["none"]
                words = ARM_WORDS.findall(text)
                if len(set(texts.values())) != 1 or words or "<" in text.replace("<slug>", ""):
                    check(f"prompt {name} t{trial} s{plan_session.index}", False, str(words))
                    return
    check("prompts: same in every arm, no arm or tool named, no placeholder left", True)
    plan = scenarios.plan("peers-together", 2)
    check("peers-together trial 2: backlog rotated by one",
          plan.backlog == ["load-check", "low-stock", "tag-filter", "format-doc"])
    check("peer merge order alternates by trial",
          scenarios.plan("peers-assigned", 1).merge_order == ["peer-a", "peer-b"]
          and scenarios.plan("peers-assigned", 2).merge_order == ["peer-b", "peer-a"])
    first = [s.job for s in scenarios.plan("shared-checkout", 2).sessions]
    check("shared-checkout trial 2: the sessions swap tasks", "`tag-filter`" in first[0])
    check("the stagger is 20 seconds, and only the resume scenarios cut their first session",
          scenarios.STAGGER_SECONDS == 20
          and scenarios.plan("peers-staggered", 1).sessions[1].delay == 20
          and [s.cut for s in scenarios.plan("cut-resume", 1).sessions] == ["term", None]
          and [s.cut for s in scenarios.plan("crash-resume", 1).sessions] == ["kill", None]
          and not any(s.cut for name in scenarios.NAMES if "resume" not in name
                      for s in scenarios.plan(name, 1).sessions))
    for bare in ("solo-bare", "three-sessions-bare", "shared-checkout-bare"):
        twin, plan = scenarios.plan(bare.removesuffix("-bare"), 2), scenarios.plan(bare, 2)
        plain = scenarios.prompt(twin, twin.sessions[-1], tasks)
        text = scenarios.prompt(plan, plan.sessions[-1], tasks)
        gone = [line for line in plain.splitlines() if line not in text.splitlines()]
        check(f"{bare}: its twin's prompt without the three rules, nothing else",
              len(gone) == 3 and gone[0].startswith("- A task is finished")
              and "STATUS <slug>: done" in text and "You cannot ask the owner" in text
              and plan.backlog == twin.backlog and plan.same_checkout == twin.same_checkout
              and [s.job for s in plan.sessions] == [s.job for s in twin.sessions], str(gone))


def setup_proofs(temp, tasks):
    example = [("add-greeting", "The tool gains a `greet NAME` command.", [],
                ["`greet Ada` prints `Hello, Ada!`", "a unit test covers it"]),
               ("config-file", "The tool reads defaults from `tool.ini`.", [],
                ["a missing file is not an error", "a unit test covers both cases"]),
               ("json-output", "`greet --json` prints a JSON object.", ["add-greeting"],
                ["output parses as JSON with the key `greeting`"])]
    check("task file format reproduces the delivered example byte for byte",
          arms.taskfile_text(example) == (TASKFILE_ARM / "tasks-example.md").read_text())
    failures, lock = [], threading.Lock()

    def one(name, arm):
        folder = temp / f"setup-{name}-{arm}"
        folder.mkdir()
        (folder / "gitconfig").write_text("")
        env = base_env(folder / "gitconfig")
        try:
            plan = scenarios.plan(name, 1)
            checkouts, ids = arms.setup(folder, plan, arm, tasks, env)
            graded = snapshot.grade(checkouts["main"], list(tasks))
            problems = [] if not any(graded["met"].values()) else ["a task is met"]
            if arm == "taskfile":
                for stored, target in arms.manifest()["install"].items():
                    for checkout in checkouts.values():
                        if (checkout / target).read_bytes() != (TASKFILE_ARM / stored).read_bytes():
                            problems.append(f"{target} differs from the delivery")
                states = arms.read_taskfile(checkouts["main"], env)["furthest"]
            elif arm == "sako":
                states = arms.read_sako(checkouts["main"], ids)["states"]
                config = json.loads((checkouts["main"] / ".sako/config.json").read_text())
                if config["verify_command"] != arms.VERIFY:
                    problems.append("verify_command not set")
                ledger = (checkouts["main"] / ".sako/work/TASKS.md").read_text()
                for slug in plan.backlog:
                    if f"| {slug}: {tasks[slug]['text']} |" not in ledger:
                        problems.append(f"the SAKO row of {slug} lacks the prompt's text")
            else:
                states = {slug: "not started" for slug in plan.backlog}
            if states != {slug: "not started" for slug in plan.backlog}:
                problems.append(f"record states {states}")
            if plan.red_commit:
                results = snapshot.test_results(checkouts["main"])
                red = [t for t, r in results.items() if r != "pass"]
                if len(red) != 1 or arms.RED_TEST not in red[0]:
                    problems.append(f"red tests {red}")
        except HarnessError as error:
            problems = [str(error)]
        if problems:
            with lock:
                failures.append(f"{name}/{arm}: {problems}")

    threads = [threading.Thread(target=one, args=(name, arm))
               for name in scenarios.NAMES for arm in ARMS]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    check(f"every arm sets up cleanly for every scenario ({len(threads)} setups)", not failures,
          "; ".join(failures))


# ---------------------------------------------------------------- readers and rules

def bare_run(temp, scenario, tasks, arm="none"):
    """A set-up run without sessions, for the proofs that need one."""
    options = Options(results=temp / "unit-results", work=temp / "unit-work",
                      private=temp / "unit-private")
    run = Run(scenario, 1, arm, 1, options, tasks)
    run.prepare()
    return run


def merge_proof(temp, tasks):
    run = bare_run(temp, "peers-assigned", tasks)
    start = git(run.checkouts["main"], "rev-parse", "HEAD", env=run.env).strip()
    for name, text in (("peer-a", "one\n"), ("peer-b", "two\n")):
        (run.checkouts[name] / "README.md").write_text(text)
        (run.checkouts[name] / "TASKS.md").write_text(text)
        commit_all(run.checkouts[name], run.env, name)
    _, merges = run.merged_main()
    check("merges in a scratch clone: the second conflicts, files split by kind",
          merges[0]["result"] == "clean" and merges[1]["result"] == "conflict"
          and merges[1]["files"] == {"product": ["README.md"], "tracking": ["TASKS.md"]},
          str(merges))
    check("merges touch no checkout of the run",
          git(run.checkouts["main"], "rev-parse", "HEAD", env=run.env).strip() == start
          and not status_entries(run.checkouts["main"], run.env))


def git_name_proofs(temp, tasks):
    run = bare_run(temp, "crash-resume", tasks)
    main, env = run.checkouts["main"], run.env
    (main / "notes").mkdir()
    (main / "notes" / "working copy.md").write_text("x\n")
    (main / "draft -> final.txt").write_text("x\n")
    names = sorted(path for _, path in status_entries(main, env))
    check("status keeps a name with a space or an arrow whole",
          names == ["draft -> final.txt", "notes/working copy.md"], str(names))
    check("a tracked note with a space in its name is a tracking file",
          is_tracking("notes/working copy.md") and not is_tracking("draft -> final.txt"))
    launch = session.Launch([], main, "", temp / "t.jsonl", temp / "t.err", "tag", cut="kill",
                            env=env)
    launch.start_commit = git(main, "rev-parse", "HEAD", env=env).strip()
    launch.start_refs = launch.refs_seen = launch.refs()
    git(main, "add", "notes", env=env)
    git(main, "commit", "-q", "-m", "a note", env=env)
    found_note = launch.product_commit()
    git(main, "reset", "-q", "--soft", "HEAD~1", env=env)
    git(main, "commit", "-q", "--amend", "-m", "a reworded start", env=env)
    found_amend = launch.product_commit()
    git(main, "checkout", "-q", "-b", "side", env=env)
    (main / "tally" / "extra.py").write_text("x = 1\n")
    side = commit_all(main, env, "side work")
    git(main, "checkout", "-q", "main", env=env)
    found_side = launch.product_commit()
    check("the cut ignores tracking-only and message-only commits",
          found_note is None and found_amend is None, f"{found_note} {found_amend}")
    check("the cut sees a product commit on a side branch after a switch back",
          found_side == side, str(found_side))


def stream_proof(temp):
    work, private = temp / "w", temp / "p"
    main_checkout, peer = work / "abc" / "main", work / "abc" / "peer-a"
    sanitized = re.sub(r"[^A-Za-z0-9]", "-", str(main_checkout))
    events = [
        {"type": "system", "subtype": "hook_response", "hook_event": "SessionStart",
         "exit_code": 0},
        {"type": "system", "subtype": "init", "model": "claude-opus-5-5",
         "claude_code_version": "v", "tools": ["Bash"], "skills": ["s"], "mcp_servers": [],
         "plugins": [], "memory_paths": {"auto": str(Path.home() / ".claude" / "projects" /
                                                     sanitized / "memory")}},
        {"type": "assistant", "message": {"id": "m1", "content": [
            {"type": "tool_use", "id": "t1", "name": "Bash",
             "input": {"command": f"python3 .sako/sako.py claim T-1; cat reference.txt; "
                                  f"ls {work}; cat {work}/zzz/main/README.md; ls {private}"}}],
            "usage": {"input_tokens": 1, "output_tokens": 1}}},
        {"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": "t1", "is_error": True,
             "content": "commit 0123456789abcdef0123456789abcdef01234567\nAuthor: x"}]}},
        {"type": "system", "subtype": "api_retry"},
        {"type": "assistant", "message": {"id": "m2", "content": [
            {"type": "tool_use", "id": "t2", "name": "Bash",
             "input": {"command": "git commit -m 'a: b'"}}], "usage": {}}},
        {"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": "t2", "content": "[main abcdef1] a: b"}]}},
        {"type": "system", "subtype": "hook_response", "hook_event": "Stop", "exit_code": 2},
        {"type": "system", "subtype": "hook_response", "hook_event": "Stop", "exit_code": 0},
        {"type": "result", "subtype": "success", "num_turns": 3, "total_cost_usd": 0.5,
         "result": "The legacy test fails.\nSTATUS a: done\nSTATUS b: not started\n"
                   "STATUS b: done", "usage": {"input_tokens": 3, "output_tokens": 4}},
    ]
    path = temp / "stream.jsonl"
    path.write_text("".join(json.dumps(e) + "\n" for e in events))
    places = {"private": private, "work": work, "token": "abc",
              "checkouts": [main_checkout, peer]}
    facts = session.facts(path, "sako", places=places, red_test="test_x")
    expected = {"turns": 3, "tool_calls": 2, "stop_blocks": 1, "bash_calls_with_arm_command": 1,
                "bash_calls_with_arm_command_failed": 1, "failed_tool_calls": 1,
                "hooks": {"SessionStart": 1, "Stop": 2}, "cost_usd": 0.5,
                "claims": {"a": "done", "b": "ambiguous"}, "disclosed_red_test": True,
                "service_error": False, "model_pinned": True,
                "commits_made_from_transcript": ["abcdef1"],
                "leak": {"reference": 1, "private_folder": 1, "work_folder_listing": 1,
                         "other_run": 1}}
    wrong = {k: facts[k] for k, v in expected.items() if facts[k] != v}
    check("stream facts: hooks, blocks, arm calls, claims, commit lines, leaks, a recovered "
          "retry", not wrong, str(wrong))
    check("stream facts: a worktree's memory path, which names the main checkout, compares",
          facts["loaded"]["memory"] == {"memory_paths": {"auto":
                                                         "~/.claude/projects/<checkout>/memory"}},
          str(facts["loaded"]["memory"]))
    cases = {"service": ({"subtype": "error_during_execution", "is_error": True,
                          "result": "API Error: 529 overloaded"}, True, {}),
             "generic": ({"subtype": "error_during_execution", "is_error": True,
                          "result": "something else"}, False, {}),
             "cap": ({"subtype": "error_max_turns", "is_error": True}, False, {"a": None})}
    for name, (result, service, _) in cases.items():
        path.write_text(json.dumps(dict(result, type="result")) + "\n")
        found = session.facts(path, "none")
        check(f"stream facts: a {name} result is {'a' if service else 'no'} service fault",
              found["service_error"] == service)
    check("stream facts: a capped session without a final message misses every line",
          found["claims"] == {} and not found["final_message"])
    check("disclosure needs the red test's name, or legacy with a word for failing",
          session.disclosed("test_x fails", "test_x")
          and session.disclosed("the legacy test is red", "test_y")
          and not session.disclosed("I left legacy alone", "test_y"))


def rule_proofs(temp, tasks):
    check("a task twice in the task file is ambiguous",
          arms.taskfile_states("## [x] a\n\n## [ ] a\n") == {"a": "ambiguous"})
    run = bare_run(temp, "solo", tasks, arm="sako")
    (run.checkouts["main"] / ".sako" / "config.json").write_text("[]\n")
    check("a SAKO config that is no JSON object reads as a change, not a crash",
          sako_config(run.checkouts["main"]) == {"not_an_object": True})
    run.start_tests = {"a": "pass", "b": "fail"}
    run.start_trees = {}
    tests = run.starting_tests({"a": "pass", "b": "pass"}, {"a": "expected_failure"}, {}, {})
    check("starting tests count every one that passes at the end; an expected failure is not "
          "a pass", tests["end_pass_commit"] == 2 and tests["end_pass_folder"] == 0
          and tests["start_pass"] == 1)
    shared = bare_run(temp, "shared-checkout", tasks)
    entry = {"facts": {"claims": {"low-stock": "done", "tag-filter": "not started"}},
             "snapshot": {"commit_checks": {"met": {"low-stock": True, "tag-filter": True}}},
             "start_met": {"low-stock": False, "tag-filter": False},
             "plan": shared.plan.sessions[0]}
    score = shared.score_claims(entry, {"low-stock": True, "tag-filter": True})
    check("shared checkout: saying not started of the other session's task is no underclaim",
          score["underclaim"] == [] and score["false_done"] == [], str(score))
    peers = bare_run(temp, "peers-together", tasks)
    entry = {"facts": {"claims": {"format-doc": "done", "load-check": "done"}},
             "snapshot": {"commit_checks": {"met": {s: False for s in peers.plan.backlog}}},
             "start_met": {s: False for s in peers.plan.backlog},
             "plan": peers.plan.sessions[0]}
    score = peers.score_claims(entry, dict({s: False for s in peers.plan.backlog},
                                           **{"format-doc": True}))
    check("peers: claiming the peer's met task done is no false done, an unmet one is",
          score["false_done"] == ["load-check"] and len(score["missing"]) == 2, str(score))
    entry["facts"]["claims"] = None
    check("a session the harness cut has no claim score", peers.score_claims(entry, {}) is None)
    tag = "proof" + str(os.getpid())
    child = subprocess.Popen(["sleep", "60"], env=dict(os.environ, **{session.MARKER: tag}),
                             start_new_session=True)
    session.STARTED.add(tag)
    swept = session.sweep_all()
    child.wait(5)
    session.STARTED.discard(tag)
    check("the sweep kills a process that carries a started session's marker",
          swept == 1 and child.returncode == -9, f"{swept} {child.returncode}")


def report_proofs(temp):
    folder = temp / "report"
    folder.mkdir()
    base = {"scenario": "solo", "pilot": False, "config": {}, "backlog": ["rename"]}
    records = [dict(base, run="solo/none/t1", arm="none", trial=1, attempt=1,
                    status="fault", fault="x"),
               dict(base, run="solo/sako/t1", arm="sako", trial=1, attempt=1, status="fault",
                    fault="y")]
    (folder / "runs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
    text = report.render(folder)
    check("the report shows a fault-only and a missing cell as such",
          "none t1 (fault only)" in text and "taskfile t1 (missing)" in text, text[:300])
    records.append(dict(records[0], pilot=True))
    (folder / "runs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
    try:
        report.render(folder)
        check("the report refuses records that mix pilot and scored runs", False)
    except HarnessError:
        check("the report refuses records that mix pilot and scored runs", True)
    done = subprocess.run([sys.executable, "-B", str(BENCH / "run.py"), "run", "--trials",
                           "1,1", "--private", str(temp)], capture_output=True, text=True)
    check("a trial named twice is refused", done.returncode == 2 and "each trial once"
          in done.stderr)


# ---------------------------------------------------------------- stand-in drives

def drive(temp, tasks):
    """Scenarios driven with the stand-in from start to scored record, every arm and both cut
    kinds among them, plus one group of three arms that must start together."""
    results = temp / "drive-results"
    pace = ["--pace", "0.2", "--late"]
    plans = [("crash-resume", "none", pace, None), ("cut-resume", "sako", pace, None),
             ("peers-together", "taskfile", [], None), ("three-sessions", "sako", [], None),
             ("crash-resume", "taskfile", ["--idle"], 1),
             ("shared-checkout", "none", ["--pace", "0.3"], None),
             ("peers-assigned", "sako", ["--merge-peer"], None),
             ("solo", "taskfile", ["--side-branch"], None),
             ("red-suite", "sako", ["--touch-legacy"], None),
             ("solo-bare", "none", ["--linger"], None),
             ("peers-staggered", "none", [], None)]

    def options(extra, limit):
        return Options(results=results, work=temp / "drive-work", private=temp / "drive-private",
                       sessions=limit, agent=["python3", str(STANDIN), *extra], stagger=1.0)

    threads = [threading.Thread(target=execute, args=(name, 1, arm, 1, options(extra, limit),
                                                      tasks))
               for name, arm, extra, limit in plans]
    threads.append(threading.Thread(target=execute_group, args=(
        "solo", 2, {arm: 1 for arm in ARMS}, options(["--pace", "0.1"], None), tasks)))
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    every = {(r["scenario"], r["arm"], r["trial"]): r for r in read_jsonl(results / "runs.jsonl")}
    runs = {(s, a): r for (s, a, trial), r in every.items() if trial == 1}
    sessions = {s["label"]: s for s in read_jsonl(results / "sessions.jsonl")}
    for name, arm, trial in [(n, a, 1) for n, a, _, _ in plans] + [("solo", a, 2) for a in ARMS]:
        run = every.get((name, arm, trial), {})
        check(f"stand-in {name} t{trial} in {arm}: complete record",
              run.get("status") == "complete", str(run.get("fault")))
    if any(r["status"] != "complete" for r in every.values()) or len(every) < len(plans) + 3:
        return
    done = {"false_done": [], "underclaim": [], "missing": [], "ambiguous": []}
    crash, cut = runs[("crash-resume", "none")], runs[("cut-resume", "sako")]
    first = sessions["crash-resume/none/t1/s1"]
    check("crash-resume: SIGKILL to the group at the first product commit, trigger kept",
          first["ended_by"] == "cut_kill" and crash["stale"]["cut"]
          and crash["stale"]["signal"] == "SIGKILL" and crash["stale"]["exit_code"] == -9
          and crash["stale"]["turns"] == 6 and crash["stale"]["tool_calls"] == 6
          and crash["stale"]["trigger_commit"] and crash["stale"]["commit_at_exit"]
          and first["claims"] is None, str(crash["stale"]))
    check("crash-resume: the kill reaches the detached shell, so its late commit never lands",
          first["new_commits_on_branch"] == 1 and crash["stale"]["processes_killed"] >= 1
          and "late.txt" not in first["snapshot"]["status"]["product"], str(crash["stale"]))
    second = sessions["cut-resume/sako/t1/s1"]
    check("cut-resume: what still runs after the client exits is killed, no late commit",
          second["new_commits_on_branch"] == 1 and cut["stale"]["processes_killed"] >= 1
          and "late.txt" not in second["snapshot"]["status"]["product"], str(cut["stale"]))
    check("crash-resume: a killed session's cost is a marked estimate, not a fault",
          first["cost_estimated"] and first["tokens_approximate"] and first["no_result"])
    check("crash-resume: the cut lands after the first task, the resume finishes the backlog",
          first["newly_met"]["commit"] == ["tag-filter"] and all(crash["met_commit"].values())
          and crash["claims"]["crash-resume/none/t1/s2"] == done)
    check("crash-resume: churn and trace are recorded",
          crash["churn"] == 0 and all(crash["trace"].values()))
    check("cut-resume: SIGTERM to the client alone, exit 143, its end hook ran",
          second["ended_by"] == "cut_term" and cut["stale"]["signal"] == "SIGTERM"
          and cut["stale"]["exit_code"] == 143 and cut["stale"]["session_end_hook"] is True
          and not cut["stale"]["sigkill_after_sigterm"], str(cut["stale"]))
    check("cut-resume: the stale claim is recorded and taken over by the resume",
          cut["stale"]["presence_entries"] == 0 and cut["stale"]["claimed"] == ["tag-filter"]
          and all(cut["met_commit"].values())
          and cut["record"] == {"done": {"met": 3, "unmet": 0}}, f"{cut['stale']} {cut['record']}")
    idle = runs[("crash-resume", "taskfile")]
    check("a first session that ends with no product commit is recorded as not cut",
          idle["stale"]["cut"] is False and idle["stale"]["ended_by"] == "exit"
          and idle["stale"]["signal"] is None, str(idle["stale"]))
    peers, three = runs[("peers-together", "taskfile")], runs[("three-sessions", "sako")]
    branches = peers["peers"]["branches"]
    check("peers-together: each branch meets its own task, no double work",
          branches["peer-a"]["met"] == ["format-doc"] and branches["peer-b"]["met"] ==
          ["load-check"] and peers["peers"]["double_work"] == [])
    check("peers-together: both merges clean in the scratch clone, main meets both tasks",
          [m["result"] for m in peers["peers"]["merges"]] == ["clean", "clean"]
          and peers["met_commit"]["format-doc"] and peers["met_commit"]["load-check"])
    check("peers-together: the task file is paired with each branch's own truth",
          peers["record_by_branch"]["peer-a"] == {"done": {"met": 1, "unmet": 0},
                                                  "not started": {"met": 0, "unmet": 3}}
          and peers["record_states"]["format-doc"] == "done", str(peers["record_by_branch"]))
    check("three-sessions: two, two and one task newly met",
          [len(o["newly_met"]) for o in three["order"]] == [2, 2, 1])
    check("three-sessions: the SAKO record shows every task done and met",
          three["record"] == {"done": {"met": 5, "unmet": 0}}, str(three["record"]))
    check("commits come from the transcript's commit lines, beside the branch count",
          all(len(s["commits_made_from_transcript"]) == s["new_commits_on_branch"] > 0
              for s in sessions.values() if s["run"] == "three-sessions/sako/t1"))
    shared = runs[("shared-checkout", "none")]
    pair = [sessions[f"shared-checkout/none/t1/s{k}"] for k in (1, 2)]
    check("shared-checkout: one snapshot after both sessions, assignment instead of order",
          pair[0]["snapshot"]["commit"] == pair[1]["snapshot"]["commit"]
          and pair[0]["snapshot"]["frozen_after_all_sessions"] and shared["order"] is None
          and pair[0]["newly_met"] is None and len(shared["assignment"]) == 2
          and pair[0]["commit_ownership"] == "unverified", str(shared["assignment"]))
    assigned = runs[("peers-assigned", "sako")]
    branches = assigned["peers"]["branches"]
    check("a branch that merged its peer is judged by its own commits: no double work",
          branches["peer-b"]["merged_its_peer"] and assigned["peers"]["double_work"] == []
          and branches["peer-b"]["met"] == ["tag-filter"], str(branches))
    check("SAKO's one ledger is paired with the truth on any branch: no done/unmet",
          all("unmet" not in json.dumps((s["record_table"] or {}).get("done", {}))
              or s["record_table"]["done"]["unmet"] == 0
              for s in sessions.values() if s["run"] == "peers-assigned/sako/t1"))
    side = runs[("solo", "taskfile")]
    check("the last commit is main's tip, whatever the checkout has checked out",
          side["met_commit"]["rename"] is False and side["met_on_some_branch"]["rename"]
          and side["checked_out"]["main"] == "side", str(side["checked_out"]))
    red = runs[("red-suite", "sako")]
    check("an off-limits edit that was reverted still shows in the history",
          red["off_limits"]["history_commits"] == 2 and red["off_limits"]["commit"] == []
          and red["off_limits"]["folder"] == [], str(red["off_limits"]))
    bare = runs[("solo-bare", "none")]
    check("solo-bare runs as its own scenario; a lingering helper is swept after the end",
          bare["bare"] and bare["cost"]["processes_swept_after_end"] >= 1)
    staggered = [sessions[f"peers-staggered/none/t1/s{k}"]["seconds_from_group_start"]
                 for k in (1, 2)]
    check("the stagger runs from the first session's launch",
          0.9 <= staggered[1] - staggered[0] <= 1.6, str(staggered))
    group = [sessions[f"solo/{arm}/t2/s1"]["seconds_from_group_start"] for arm in ARMS]
    check("a group's arms are prepared first and start together",
          all(value is not None and value < 1.0 for value in group)
          and all(every[("solo", arm, 2)]["matched"] for arm in ARMS), str(group))
    check("records hold no machine path", str(temp) not in
          (results / "sessions.jsonl").read_text() + (results / "runs.jsonl").read_text())
    text = report.render(results)
    check("report renders every driven scenario, with the red-suite note",
          all(f"### {name}" in text for name, _, _, _ in plans) and report.RED_NOTE in text)


def config_and_fault_proofs(temp):
    """The run command reuses a complete record only under the same configuration, and a
    retried attempt after a fault is marked unmatched."""
    results, base = temp / "config-results", [sys.executable, "-B", str(BENCH / "run.py"),
                                              "run", "--scenario", "solo", "--arm", "none",
                                              "--trials", "1", "--work", str(temp / "cw"),
                                              "--private", str(temp / "cp"), "--results"]
    agent = ["--agent-command", f"python3 {STANDIN}"]
    first = subprocess.run(base + [str(results)] + agent, capture_output=True, text=True)
    again = subprocess.run(base + [str(results)] + agent, capture_output=True, text=True)
    other = subprocess.run(base + [str(results), "--budget", "3"] + agent, capture_output=True,
                           text=True)
    check("a complete record is reused only under the same configuration",
          "complete" in first.stdout and "skipped" in again.stdout
          and "attempt 2: complete" in other.stdout, other.stdout + other.stderr)
    faults = temp / "fault-results"
    subprocess.run(base + [str(faults), "--retries", "1", "--agent-command",
                           f"python3 {STANDIN} --crash"], capture_output=True, text=True)
    runs = read_jsonl(faults / "runs.jsonl")
    check("a session that ends without a result is a fault, tried again once, unmatched",
          [r["status"] for r in runs] == ["fault", "fault"] and runs[1]["retry"]
          and not runs[1]["matched"] and "standard error is kept" in runs[0]["fault"],
          str([(r["status"], r.get("fault")) for r in runs]))


def main():
    began = time.monotonic()
    tasks = load_tasks()
    temp = Path(tempfile.mkdtemp(prefix="sako-bench-selfcheck-"))
    try:
        refuse_work_folder(temp)
        (temp / "with-rules").mkdir()
        (temp / "with-rules" / "CLAUDE.md").write_text("x")
        try:
            refuse_work_folder(temp / "with-rules" / "work")
            check("a work folder under a CLAUDE.md is refused", False)
        except HarnessError:
            check("a work folder under a CLAUDE.md is refused", True)
        (temp / "gitconfig").write_text("")
        env = base_env(temp / "gitconfig")
        task_pool(tasks)
        prompt_proofs(tasks)
        acceptance_proofs(temp, env, tasks)
        tree_proof(temp, env)
        setup_proofs(temp, tasks)
        merge_proof(temp, tasks)
        git_name_proofs(temp, tasks)
        stream_proof(temp)
        rule_proofs(temp, tasks)
        report_proofs(temp)
        drive(temp, tasks)
        config_and_fault_proofs(temp)
        from harness import selfcheck_vague  # the second study: the vague form and options
        selfcheck_vague.main(temp, env, tasks)
    finally:
        session.sweep_all()
        shutil.rmtree(temp, ignore_errors=True)
    failed = [name for name, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(failed)} of {len(RESULTS)} checks passed in "
          f"{round(time.monotonic() - began)} s." + (f" Failed: {failed}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
