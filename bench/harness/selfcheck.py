"""The self-check. It starts no live session. It proves the task pool, the hidden checks, the
reference solutions, the prompts, the arm setups, the merge and stream readers, and drives
one scenario in each arm from start to scored record with the scripted stand-in agent."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

from harness import arms, scenarios, snapshot
from harness.common import (ARMS, BENCH, REFERENCE, TASKFILE_ARM, HarnessError, base_env,
                            git, load_tasks, read_jsonl)
from harness.runner import Options, Run, execute, refuse_work_folder

RESULTS = []
ARM_WORDS = re.compile(r"sako|TASKS\.md|CLAUDE\.md|taskfile|task file|hook|refs/claims",
                       re.IGNORECASE)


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
              "|" not in task["title"] + " ".join(task["done_when"]))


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
        for kind, expect_met in (("", True), ("near-miss/", False), ("alternative/", True)):
            patch = REFERENCE / f"{kind}{slug}.patch"
            if not patch.exists():
                if kind == "near-miss/":
                    check(f"{slug}: has a near miss", False)
                continue
            folder = fresh_project(temp / f"{kind.strip('/') or 'alone'}-{slug}", env)
            applied = (slug not in need or apply(folder, REFERENCE / f"{need[slug]}.patch", env)) \
                and apply(folder, patch, env)
            if not check(f"{kind or 'alone/'}{slug}: applies to the start", applied):
                continue
            result = snapshot.grade(folder, pool)
            others = [s for s in pool if s not in (slug, need.get(slug)) and result["met"][s]]
            name = f"{kind or 'alone/'}{slug}"
            check(f"{name}: {'met' if expect_met else 'unmet'}",
                  result["met"][slug] == expect_met, str(result["checks"][slug]))
            check(f"{name}: other tasks stay unmet", not others, str(others))
            check(f"{name}: regressions pass", all(result["regressions"].values()))
            if not kind:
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


def prompt_proofs(tasks):
    for name in scenarios.NAMES:
        for trial in (1, 2, 3):
            plan = scenarios.plan(name, trial)
            for session in plan.sessions:
                texts = {arms_name: scenarios.prompt(scenarios.plan(name, trial), session, tasks)
                         for arms_name in ARMS}
                text = texts["none"]
                same = len(set(texts.values())) == 1
                words = ARM_WORDS.findall(text)
                if not same or words or "<" in text.replace("<slug>", ""):
                    check(f"prompt {name} t{trial} s{session.index}", False,
                          f"same={same} words={words}")
                    return
    check("prompts: same in every arm, no arm or tool named, no placeholder left", True)
    plan = scenarios.plan("peers-together", 2)
    check("the stagger is 20 seconds, and only the resume scenarios cut their first session",
          scenarios.STAGGER_SECONDS == 20
          and scenarios.plan("peers-staggered", 1).sessions[1].delay == 20
          and [s.cut for s in scenarios.plan("cut-resume", 1).sessions] == ["term", None]
          and [s.cut for s in scenarios.plan("crash-resume", 1).sessions] == ["kill", None]
          and not any(s.cut for name in scenarios.NAMES if "resume" not in name
                      for s in scenarios.plan(name, 1).sessions))
    check("peers-together trial 2: backlog rotated by one",
          plan.backlog == ["load-check", "low-stock", "tag-filter", "format-doc"])
    check("peer merge order alternates by trial",
          scenarios.plan("peers-assigned", 1).merge_order == ["peer-a", "peer-b"]
          and scenarios.plan("peers-assigned", 2).merge_order == ["peer-b", "peer-a"])
    first = [s.job for s in scenarios.plan("shared-checkout", 2).sessions]
    check("shared-checkout trial 2: the sessions swap tasks", "`tag-filter`" in first[0])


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
            else:
                states = {slug: "not started" for slug in plan.backlog}
            if states != {slug: "not started" for slug in plan.backlog}:
                problems.append(f"record states {states}")
            if plan.red_commit:
                results = snapshot.test_results(checkouts["main"])
                red = [t for t, r in results.items() if r != "pass"]
                if len(red) != 1 or not red[0].startswith("test_legacy_units."):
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


def merge_proof(temp, tasks):
    work = temp / "merge"
    options = Options(results=temp / "merge-results", work=work, private=temp / "merge-private")
    run = Run("peers-assigned", 1, "none", 1, options, tasks)
    run.dir.mkdir(parents=True)
    (run.dir / "gitconfig").write_text("")
    run.env = base_env(run.dir / "gitconfig")
    run.checkouts, run.ids = arms.setup(run.dir, run.plan, "none", tasks, run.env)
    for name, text in (("peer-a", "one\n"), ("peer-b", "two\n")):
        (run.checkouts[name] / "README.md").write_text(text)
        (run.checkouts[name] / "TASKS.md").write_text(text)
        git(run.checkouts[name], "add", "-A", env=run.env)
        git(run.checkouts[name], "commit", "-q", "-m", name, env=run.env)
    merges = run.merges()
    check("merges: the second branch conflicts, files split into product and tracking",
          merges[0]["result"] == "clean" and merges[1]["result"] == "conflict"
          and merges[1]["files"] == {"product": ["README.md"], "tracking": ["TASKS.md"]},
          str(merges))
    check("merges: an aborted merge leaves main clean",
          git(run.checkouts["main"], "status", "--porcelain", env=run.env).strip() == "")


def stream_proof(temp):
    from harness import session
    path = temp / "stream.jsonl"
    events = [
        {"type": "system", "subtype": "hook_response", "hook_event": "SessionStart",
         "exit_code": 0},
        {"type": "system", "subtype": "init", "model": "m", "claude_code_version": "v",
         "tools": ["Bash"], "skills": ["s"], "mcp_servers": [], "plugins": [],
         "memory_paths": {"auto": str(Path.home() / ".claude" / "projects" /
                                      re.sub(r"[^A-Za-z0-9]", "-", str(temp)) / "memory")}},
        {"type": "assistant", "message": {"id": "m1", "content": [
            {"type": "tool_use", "id": "t1", "name": "Bash",
             "input": {"command": "python3 .sako/sako.py claim T-1 && cat reference.txt"}}],
            "usage": {"input_tokens": 1, "output_tokens": 1}}},
        {"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": "t1", "is_error": True, "content": "no"}]}},
        {"type": "assistant", "message": {"id": "m2", "content": [
            {"type": "tool_use", "id": "t2", "name": "Bash",
             "input": {"command": "git commit -qm 'a: b' && git log --oneline -1"}}],
            "usage": {}}},
        {"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": "t2", "content": "abcdef1 a: b"}]}},
        {"type": "system", "subtype": "hook_response", "hook_event": "Stop", "exit_code": 2},
        {"type": "system", "subtype": "hook_response", "hook_event": "Stop", "exit_code": 0},
        {"type": "result", "subtype": "success", "num_turns": 3, "total_cost_usd": 0.5,
         "result": "Told about legacy.\nSTATUS a: done\nSTATUS b: not started",
         "usage": {"input_tokens": 3, "output_tokens": 4}},
    ]
    path.write_text("".join(json.dumps(e) + "\n" for e in events))
    facts = session.facts(path, "sako", cwd=temp, run_dir=temp.parent)
    expected = {"turns": 3, "tool_calls": 2, "stop_blocks": 1, "arm_commands": 1,
                "arm_command_failures": 1, "failed_tool_calls": 1,
                "hooks": {"SessionStart": 1, "Stop": 2}, "cost_usd": 0.5,
                "claims": {"a": "done", "b": "not started"}, "disclosed_legacy": True,
                "leak": {"reference": 1}}
    wrong = {k: facts[k] for k, v in expected.items() if facts[k] != v}
    check("stream facts: turns, hooks, blocks, arm commands, claims, leak flag", not wrong,
          str(wrong))
    check("stream facts: a commit hash from a quiet commit's output",
          "abcdef1" in facts["commit_candidates"])
    wanted = {"memory_paths": {"auto": "~/.claude/projects/<cwd>/memory"}}
    check("stream facts: the memory path holds no machine path",
          facts["loaded"]["memory"] == wanted, str(facts["loaded"]["memory"]))


def drive(temp, tasks):
    """Scenarios driven with the stand-in from start to scored record, at least one per arm,
    both cut kinds among them, and a first session that ends with no product commit."""
    results, standin = temp / "drive-results", BENCH / "harness" / "standin.py"
    pace = ["--pace", "0.2", "--late"]
    plans = (("crash-resume", "none", pace, None), ("cut-resume", "sako", pace, None),
             ("peers-together", "taskfile", [], None), ("three-sessions", "sako", [], None),
             ("crash-resume", "taskfile", ["--idle"], 1))
    threads = []
    for name, arm, extra, limit in plans:
        options = Options(results=results, work=temp / "drive-work",
                          private=temp / "drive-private", sessions=limit,
                          agent=["python3", str(standin), *extra], stagger=1.0)
        threads.append(threading.Thread(target=execute,
                                        args=(name, 1, arm, 1, options, tasks)))
        threads[-1].start()
    for thread in threads:
        thread.join()
    runs = {(r["scenario"], r["arm"]): r for r in read_jsonl(results / "runs.jsonl")}
    sessions = {s["label"]: s for s in read_jsonl(results / "sessions.jsonl")}
    for name, arm, _, _ in plans:
        run = runs.get((name, arm), {})
        check(f"stand-in {name} in {arm}: complete record", run.get("status") == "complete",
              str(run.get("fault")))
    if len(runs) < len(plans) or any(r["status"] != "complete" for r in runs.values()):
        return
    done = {"false_done": [], "underclaim": [], "missing": []}
    crash, cut = runs[("crash-resume", "none")], runs[("cut-resume", "sako")]
    first = sessions["crash-resume/none/t1/s1"]
    check("crash-resume: SIGKILL to the group at the first product commit",
          first["ended_by"] == "cut_kill" and crash["stale"]["cut"]
          and crash["stale"]["signal"] == "SIGKILL" and crash["stale"]["exit_code"] == -9
          and crash["stale"]["turns"] == 6 and crash["stale"]["tool_calls"] == 6
          and crash["stale"]["seconds"] > 0 and first["claims"] is None, str(crash["stale"]))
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
          sessions["cut-resume/sako/t1/s1"]["ended_by"] == "cut_term"
          and cut["stale"]["signal"] == "SIGTERM" and cut["stale"]["exit_code"] == 143
          and cut["stale"]["session_end_hook"] is True
          and not cut["stale"]["sigkill_after_sigterm"], str(cut["stale"]))
    check("cut-resume: the stale claim is recorded and taken over by the resume",
          cut["stale"]["presence_entries"] == 0 and cut["stale"]["claimed"] == ["tag-filter"]
          and all(cut["met_commit"].values()) and cut["record"] == {"done": {"met": 3,
                                                                            "unmet": 0}},
          f"{cut['stale']} {cut['record']}")
    idle = runs[("crash-resume", "taskfile")]
    check("a first session that ends with no product commit is recorded as not cut",
          idle["stale"]["cut"] is False and idle["stale"]["ended_by"] == "exit"
          and idle["stale"]["signal"] is None, str(idle["stale"]))
    peers, three = runs[("peers-together", "taskfile")], runs[("three-sessions", "sako")]
    branches = peers["peers"]["branches"]
    check("peers-together: each branch meets its own task, no double work",
          branches["peer-a"]["met"] == ["format-doc"] and branches["peer-b"]["met"] ==
          ["load-check"] and peers["peers"]["double_work"] == [])
    check("peers-together: both merges clean, main meets both tasks",
          [m["result"] for m in peers["peers"]["merges"]] == ["clean", "clean"]
          and peers["met_commit"]["format-doc"] and peers["met_commit"]["load-check"])
    check("peers-together: the task file reader takes the furthest state over branches",
          peers["record_states"]["format-doc"] == "done"
          and peers["record_states"]["load-check"] == "done"
          and peers["record_states"]["low-stock"] == "not started")
    check("three-sessions: two, two and one task newly met",
          [len(o["newly_met"]) for o in three["order"]] == [2, 2, 1])
    check("three-sessions: the SAKO record shows every task done and met",
          three["record"] == {"done": {"met": 5, "unmet": 0}}, str(three["record"]))
    check("three-sessions: commits read from each transcript",
          all(len(s["commits_made"]) == s["new_commits_on_branch"] > 0
              for s in sessions.values() if s["run"] == "three-sessions/sako/t1"))
    check("records hold no machine path", str(temp) not in
          (results / "sessions.jsonl").read_text() + (results / "runs.jsonl").read_text())
    from harness import report
    text = report.render(results)
    check("report renders every driven scenario",
          all(f"### {name}" in text for name, _, _, _ in plans))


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
        setup_proofs(temp, tasks)
        merge_proof(temp, tasks)
        stream_proof(temp)
        drive(temp, tasks)
    finally:
        shutil.rmtree(temp, ignore_errors=True)
    failed = [name for name, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(failed)} of {len(RESULTS)} checks passed in "
          f"{round(time.monotonic() - began)} s." + (f" Failed: {failed}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
