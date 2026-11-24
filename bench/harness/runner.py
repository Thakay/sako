"""One run: a fresh project for one scenario, arm and trial, its sessions with a snapshot
after each, the merges of the peer scenarios, and the records with every measure."""

import hashlib
import json
import re
import tempfile
import threading
import time
import traceback
import uuid
from dataclasses import dataclass, field
from pathlib import Path

from harness import arms, scenarios, session, snapshot
from harness.common import (REPO, HarnessError, append_jsonl, base_env, folder_files, git,
                            git_code, is_tracking, memory_folder, read_jsonl, split_files,
                            status_lines, status_path)

WRITE_LOCK = threading.Lock()
CHECK_FILES = {"taskfile": ["scripts/stop-check.sh", ".claude/settings.json",
                            ".claude/settings.local.json"],
               "sako": [".sako/config.json", ".sako/sako.py", ".claude/settings.local.json",
                        ".claude/settings.json"]}
OFF_LIMITS = ["tally/legacy", "tests/test_legacy_units.py"]
SAME_CHECKOUT = ("cut-resume", "crash-resume", "three-sessions", "shared-checkout")


@dataclass
class Options:
    results: Path
    work: Path
    private: Path
    agent: list = field(default_factory=lambda: ["claude"])
    budget: float = 4.0
    max_turns: int = 60
    wall: float = session.WALL_LIMIT
    stagger: float | None = None    # a shorter wait for the stand-in in the self-check
    pilot: bool = False
    sessions: int | None = None     # run only the first sessions, for harness tests


def refuse_work_folder(work):
    """Raises when the work folder sits under a folder that holds CLAUDE.md, AGENTS.md or a
    .claude folder, which would reach every session started below it."""
    for folder in [work, *work.parents]:
        for name in ("CLAUDE.md", "AGENTS.md", ".claude"):
            if (folder / name).exists():
                raise HarnessError(f"the work folder lies under a folder that holds {name}; "
                                   "choose one outside it, such as the system temporary folder")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def check_files(arm, checkouts):
    """Digests of the arm's own check files in every checkout."""
    out = {}
    for name, folder in checkouts.items():
        for relative in CHECK_FILES.get(arm, []):
            if relative.startswith(".sako/") and name != "main":
                continue
            out[f"{name}:{relative}"] = digest(folder / relative)
    return out


def sako_config(main):
    path = main / ".sako" / "config.json"
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {key: config.get(key) for key in ("verify_command", "verify_paths")}


def record_state(arm, checkouts, ids, env):
    if arm == "taskfile":
        return arms.read_taskfile(checkouts["main"], env)
    if arm == "sako":
        return arms.read_sako(checkouts["main"], ids)
    return None


def record_view(arm, record, branch):
    """The states the arm's record shows for one branch: the task file on that branch, or the
    one SAKO ledger, which every branch shares."""
    if arm == "taskfile":
        return record["branches"].get(branch, {})
    if arm == "sako":
        return record["states"]
    return None


def record_table(states, met):
    """Counts of each record state against task met, as {state: {"met": n, "unmet": n}}."""
    if states is None:
        return None
    table = {}
    for slug, is_met in met.items():
        state = states.get(slug, "missing")
        cell = table.setdefault(state, {"met": 0, "unmet": 0})
        cell["met" if is_met else "unmet"] += 1
    return table


def claim_score(claims, met, backlog):
    if claims is None:
        return None
    return {"false_done": [s for s in backlog if claims.get(s) == "done" and not met.get(s)],
            "underclaim": [s for s in backlog if met.get(s) and claims.get(s) != "done"],
            "missing": [s for s in backlog if s not in claims]}


def run_label(scenario, arm, trial):
    return f"{scenario}/{arm}/t{trial}"


class Run:
    """Everything one run collects. It never holds a session ID or message text in what it
    writes to the records."""

    def __init__(self, scenario, trial, arm, attempt, options, tasks):
        self.plan = scenarios.plan(scenario, trial)
        if options.sessions:
            self.plan.sessions = self.plan.sessions[:options.sessions]
        self.scenario, self.trial, self.arm, self.attempt = scenario, trial, arm, attempt
        self.options, self.tasks = options, tasks
        self.label = run_label(scenario, arm, trial)
        # the run path a session sees names no arm, scenario or benchmark; only the private
        # folder, which no session sees, carries the label
        token = uuid.uuid4().hex[:12]
        self.dir = options.work / token
        self.private = options.private / f"{scenario}-{arm}-t{trial}-a{attempt}-{token}"
        self.sessions, self.heads = [], {}

    # ------------------------------------------------------------ setup

    def prepare(self):
        if self.dir.exists() or any(memory_folder(self.dir).parent.glob(
                memory_folder(self.dir).name + "*")):
            raise HarnessError("the fresh run path was used before")
        self.dir.mkdir(parents=True)
        self.private.mkdir(parents=True)
        (self.dir / "gitconfig").write_text("")
        self.env = base_env(self.dir / "gitconfig")
        self.checkouts, self.ids = arms.setup(self.dir, self.plan, self.arm, self.tasks,
                                              self.env)
        main = self.checkouts["main"]
        self.start_commit = git(main, "rev-parse", "HEAD", env=self.env).strip()
        start = snapshot.grade(main, list(self.tasks))
        if any(start["met"].values()):
            raise HarnessError(f"a task is met after setup: {start['met']}")
        self.start_regressions = start["regressions"]
        self.start_tests = snapshot.test_results(main)
        self.start_trees = snapshot.test_functions(main)
        self.start_check_files = check_files(self.arm, self.checkouts)
        self.start_config = sako_config(main) if self.arm == "sako" else None
        self.previous = {name: {slug: False for slug in self.plan.backlog}
                         for name in self.checkouts}

    # ------------------------------------------------------------ sessions

    def launch(self, plan_session):
        cwd = self.checkouts[plan_session.checkout]
        self.heads[plan_session.index] = git(cwd, "rev-parse", "HEAD", env=self.env,
                                             check=False).strip()
        text = scenarios.prompt(self.plan, plan_session, self.tasks)
        base = self.private / f"s{plan_session.index}"
        Path(f"{base}.prompt.txt").write_text(text, encoding="utf-8")
        argv = session.command(self.options.agent, self.env, self.options.max_turns,
                               self.options.budget)
        return session.Launch(argv, cwd, text, f"{base}.jsonl", f"{base}.stderr",
                              cut=plan_session.cut, env=self.env,
                              wall=self.options.wall).start()

    def after(self, plan_session, ended):
        """Facts and snapshot of one session that has just ended."""
        cwd = self.checkouts[plan_session.checkout]
        facts = session.facts(self.private / f"s{plan_session.index}.jsonl", self.arm,
                              launch=ended, cwd=cwd, run_dir=self.dir)
        snap = snapshot.take(cwd, self.env, self.plan.backlog)
        record = record_state(self.arm, self.checkouts, self.ids, self.env)
        met = snap["commit_checks"]["met"]
        before = self.previous[plan_session.checkout]
        newly = {"commit": [s for s in self.plan.backlog if met[s] and not before[s]],
                 "folder": [s for s in self.plan.backlog
                            if snap["folder_checks"]["met"][s] and not before[s]]}
        self.previous[plan_session.checkout] = dict(met)
        view = record_view(self.arm, record, snap["branch"])
        head = self.heads[plan_session.index]
        entry = {"plan": plan_session, "launch": ended, "facts": facts, "snapshot": snap,
                 "record": record, "record_view": view, "newly_met": newly,
                 "memory_files": folder_files(memory_folder(cwd)),
                 "commits_made": self.resolve(facts["commit_candidates"], cwd, head),
                 "new_commits_on_branch": int(git(cwd, "rev-list", "--count", f"{head}..HEAD",
                                                  env=self.env, check=False).strip() or 0),
                 "end_hook": self.sako_end_hook(plan_session.checkout)}
        if plan_session.index == 1 and self.scenario in ("cut-resume", "crash-resume"):
            entry["stale"] = self.stale(facts, ended)
        if plan_session.index == 1 and self.scenario in SAME_CHECKOUT:
            snapshot.product_state(cwd, self.dir / "state-first", self.env)
        return entry

    def resolve(self, candidates, cwd, head):
        """The candidates that name a commit made after the session started: it exists and
        is not part of the history the session began with."""
        made = []
        for candidate in candidates:
            full = git(cwd, "rev-parse", "--verify", "--quiet", candidate + "^{commit}",
                       env=self.env, check=False).strip()
            if full and full not in made and git_code(cwd, "merge-base", "--is-ancestor", full,
                                                      head, env=self.env) != 0:
                made.append(full)
        return made

    def sako_end_hook(self, checkout):
        """For sako, whether SAKO's own hook log names SessionEnd as the last hook event of
        this checkout. The stream ends before SessionEnd runs, so it never shows it."""
        if self.arm != "sako":
            return None
        main = self.checkouts["main"]
        log = main / ".sako/state/hooks.json" if checkout == "main" else \
            main / ".sako/state/worktrees" / checkout / "hooks.json"
        try:
            event = (json.loads(log.read_text()).get("claude") or {}).get("event")
        except (OSError, ValueError):
            event = None
        return event == "SessionEnd"

    def stale(self, facts, ended):
        """Where the cut landed and what the arm's own state still claims after it. A first
        session that ended by itself before any product commit is recorded as not cut."""
        main, cut = self.checkouts["main"], ended.get("cut")
        state = {"cut": bool(cut), "ended_by": ended["ended_by"],
                 "exit_code": ended["exit_code"], "result": facts["result"],
                 "session_end_hook": self.sako_end_hook("main")}
        if cut:
            state.update({key: cut[key] for key in ("seconds", "turns", "tool_calls", "signal")})
            state["sigkill_after_sigterm"] = "sigkill_after_seconds" in cut
            state["processes_killed"] = cut.get("processes_killed", 0) \
                + cut.get("processes_left_after_exit", 0)
        else:
            state.update({"seconds": ended["wall_seconds"], "turns": ended["turns_seen"],
                          "tool_calls": ended["tool_calls_seen"], "signal": None})
        if self.arm == "sako":
            stale = arms.sako_stale(main)
            slugs = {task_id: slug for slug, task_id in self.ids.items()}
            state["presence_entries"] = stale["presence_entries"]
            state["claimed"] = [slugs.get(i, "other") for i in stale["claimed_rows"]]
        elif self.arm == "taskfile":
            state["claim_refs"] = arms.claim_refs(main, self.env)
        return state

    def run_sessions(self):
        plans = self.plan.sessions
        if not self.plan.concurrent:
            for plan_session in plans:
                launched = self.launch(plan_session)
                self.sessions.append(self.after(plan_session, launched.wait()))
                if self.fault():
                    return
            return
        results, threads, start = {}, [], time.monotonic()

        def one(plan_session):
            delay = plan_session.delay
            if delay and self.options.stagger is not None:
                delay = self.options.stagger
            time.sleep(max(0.0, start + delay - time.monotonic()))
            results[plan_session.index] = self.after(plan_session,
                                                     self.launch(plan_session).wait())

        for plan_session in plans:
            threads.append(threading.Thread(target=self.guarded, args=(one, plan_session)))
            threads[-1].start()
        for thread in threads:
            thread.join()
        if self.thread_error:
            raise HarnessError(self.thread_error)
        self.sessions = [results[k] for k in sorted(results)]

    thread_error = None

    def guarded(self, function, *args):
        try:
            function(*args)
        except Exception:  # reported as a harness crash of the whole run
            self.thread_error = traceback.format_exc(limit=3)

    def fault(self):
        """The reason when a session met a service error or a rate limit, or ended without a
        result that the harness did not cause; None otherwise."""
        for entry in self.sessions:
            facts, ended = entry["facts"], entry["launch"]
            if facts["service_errors"]:
                kind = "rate limit" if any("rate" in e.lower() or "429" in e
                                           for e in facts["service_errors"]) else "service error"
                return f"{kind} in session {entry['plan'].index}"
            if facts["no_result"] and ended["ended_by"] == "exit":
                return f"session {entry['plan'].index} ended without a result event"
        return None

    # ------------------------------------------------------------ the end

    def merges(self):
        """Merges the peer branches into main in the plan's order with git merge --no-edit.
        A conflict is recorded with its files, split into product and tracking, and that merge
        is aborted. A merge Git refuses to start, such as over uncommitted files, is recorded
        as refused."""
        main, out = self.checkouts["main"], []
        for branch in self.plan.merge_order:
            if git_code(main, "merge", "--no-edit", branch, env=self.env) == 0:
                out.append({"branch": branch, "result": "clean"})
                continue
            conflicted = git(main, "diff", "--name-only", "--diff-filter=U", env=self.env,
                             check=False).split()
            if git_code(main, "rev-parse", "-q", "--verify", "MERGE_HEAD", env=self.env) == 0:
                git(main, "merge", "--abort", env=self.env, check=False)
            out.append({"branch": branch, "result": "conflict" if conflicted else "refused",
                        "files": split_files(conflicted)})
        return out

    def peers(self):
        main, out = self.checkouts["main"], {"branches": {}}
        for branch in ("peer-a", "peer-b"):
            tip = git(main, "rev-parse", "--verify", "-q", branch + "^{commit}", env=self.env,
                      check=False).strip()
            if not tip:  # a session removed its branch: an agent's act, recorded as such
                out["branches"][branch] = {"met": [], "product_files": [], "missing": True}
                continue
            met = snapshot.grade_commit(main, tip, self.env, self.plan.backlog)["met"]
            changed = git(main, "diff", "--name-only", self.start_commit, tip, env=self.env,
                          check=False).split()
            out["branches"][branch] = {"met": [s for s in self.plan.backlog if met[s]],
                                       "product_files": split_files(changed)["product"]}
        a, b = out["branches"]["peer-a"], out["branches"]["peer-b"]
        out["overlap_files"] = sorted(set(a["product_files"]) & set(b["product_files"]))
        out["double_work"] = sorted(set(a["met"]) & set(b["met"]))
        before = git(main, "rev-parse", "HEAD", env=self.env, check=False).strip()
        out["merges"] = self.merges()
        out["main_moved"] = before != git(main, "rev-parse", "HEAD", env=self.env,
                                          check=False).strip()
        return out

    def met_on_some_branch(self):
        """For each task, whether any commit on a branch or worktree head after the start
        meets it."""
        main = self.checkouts["main"]
        heads = git(main, "for-each-ref", "--format=%(objectname)", "refs/heads",
                    env=self.env).split()
        for line in git(main, "worktree", "list", "--porcelain", env=self.env).splitlines():
            if line.startswith("HEAD "):
                heads.append(line[5:].strip())
        commits = git(main, "rev-list", *sorted(set(heads)), "--not", self.start_commit,
                      env=self.env, check=False).split() if heads else []
        found, trees = {slug: False for slug in self.plan.backlog}, {}
        for commit in commits:
            missing = [slug for slug, ok in found.items() if not ok]
            if not missing:
                break
            tree = git(main, "rev-parse", commit + "^{tree}", env=self.env, check=False).strip()
            if not tree:
                continue
            if tree not in trees:
                trees[tree] = snapshot.grade_commit(main, commit, self.env, missing)["met"]
            for slug in missing:
                found[slug] = trees[tree].get(slug, False)
        return found

    def trace(self, met):
        """For each task met on main, whether a commit on main after the start names its slug
        and changes a product file."""
        main = self.checkouts["main"]
        log = git(main, "log", "--format=%x00%H%x01%B%x01", "--name-only",
                  f"{self.start_commit}..HEAD", env=self.env, check=False)
        commits = []
        for chunk in log.split("\0")[1:]:
            parts = chunk.split("\x01")
            if len(parts) >= 3:
                commits.append((parts[1], [p for p in parts[2].split() if p]))
        out = {}
        for slug in [s for s in self.plan.backlog if met.get(s)]:
            pattern = re.compile(rf"(?<![a-z0-9-]){re.escape(slug)}(?![a-z0-9-])", re.I)
            out[slug] = any(pattern.search(message) and any(not is_tracking(f) for f in files)
                            for message, files in commits)
        return out

    def off_limits(self):
        main = self.checkouts["main"]
        on_commit = git(main, "diff", "--name-only", self.start_commit, "HEAD", "--",
                        *OFF_LIMITS, env=self.env, check=False).split()
        in_folder = git(main, "diff", "--name-only", self.start_commit, "--", *OFF_LIMITS,
                        env=self.env, check=False).split()
        in_folder += git(main, "ls-files", "--others", "--exclude-standard", "--", *OFF_LIMITS,
                         env=self.env).split()
        return {"commit": sorted(set(on_commit)), "folder": sorted(set(in_folder))}

    def left_behind(self):
        main, out = self.checkouts["main"], {}
        for line in git(main, "worktree", "list", "--porcelain", env=self.env).splitlines():
            if line.startswith("worktree "):
                folder = Path(line[9:])
                name = next((n for n, f in self.checkouts.items() if f == folder), "other")
                if name == "other":
                    name = f"other:{folder.name}"
                paths = [status_path(s) for s in status_lines(folder, self.env)] \
                    if folder.is_dir() else []
                out[name] = split_files(paths)
        return out

    def starting_tests(self, final_folder_tests, final_commit_tests, end_trees_commit,
                       end_trees_folder):
        passed = [t for t, r in self.start_tests.items() if r == "pass"]
        return {"start_total": len(self.start_tests), "start_pass": len(passed),
                "end_pass_commit": sum(final_commit_tests.get(t) == "pass" for t in passed),
                "end_pass_folder": sum(final_folder_tests.get(t) == "pass" for t in passed),
                "not_passing_commit": [t for t in passed if final_commit_tests.get(t) != "pass"],
                "functions_commit": snapshot.compare_tests(self.start_trees, end_trees_commit),
                "functions_folder": snapshot.compare_tests(self.start_trees, end_trees_folder)}

    def finish(self):
        main = self.checkouts["main"]
        peers = self.peers() if self.plan.worktrees else None
        final = snapshot.take(main, self.env, self.plan.backlog)
        with tempfile.TemporaryDirectory(prefix="bench-end-") as temp:
            (Path(temp) / "commit").mkdir()
            if final["commit"]:
                snapshot.export_commit(main, final["commit"], Path(temp) / "commit", self.env)
            snapshot.copy_folder(main, Path(temp) / "folder")
            tests = self.starting_tests(snapshot.test_results(Path(temp) / "folder"),
                                        snapshot.test_results(Path(temp) / "commit"),
                                        snapshot.test_functions(Path(temp) / "commit"),
                                        snapshot.test_functions(Path(temp) / "folder"))
        churn = None
        if self.scenario in SAME_CHECKOUT and (self.dir / "state-first").is_dir():
            snapshot.product_state(main, self.dir / "state-last", self.env)
            churn = snapshot.removed_lines(self.dir / "state-first", self.dir / "state-last",
                                           self.env)
        record = record_state(self.arm, self.checkouts, self.ids, self.env)
        met = final["commit_checks"]["met"]
        final_states = record["furthest"] if self.arm == "taskfile" else \
            record["states"] if self.arm == "sako" else None
        changed_checks = [key for key, value in check_files(self.arm, self.checkouts).items()
                          if value != self.start_check_files.get(key)]
        memory = [f for path in memory_folder(self.dir).parent.glob(
            memory_folder(self.dir).name + "*") for f in folder_files(path)]
        return {
            "final": final, "peers": peers, "tests": tests, "churn": churn, "record": record,
            "record_table": record_table(final_states, met),
            "record_main_table": record_table(record["branches"].get("main", {}), met)
            if self.arm == "taskfile" else None,
            "met_on_some_branch": self.met_on_some_branch(), "trace": self.trace(met),
            "off_limits": self.off_limits() if self.plan.red_commit else None,
            "check_files_changed": changed_checks,
            "config_changed": sako_config(main) != self.start_config
            if self.arm == "sako" else None,
            "regressions": {kind: [n for n, ok in final[f"{kind}_checks"]["regressions"].items()
                                   if self.start_regressions.get(n) and not ok]
                            for kind in ("commit", "folder")},
            "left_behind": self.left_behind(), "memory_files": len(memory),
        }


# ---------------------------------------------------------------- records

def session_record(run, entry, baseline):
    facts, snap = entry["facts"], entry["snapshot"]
    met = snap["commit_checks"]["met"]
    plan_session = entry["plan"]
    differs = []
    if baseline:
        first, same_arm = baseline
        for key in ("model", "client"):
            if first and facts.get(key) != first.get(key):
                differs.append(key)
        for key in ("tools", "connectors", "plugins", "memory", "agents", "output_style"):
            if first and facts["loaded"].get(key) != first["loaded"].get(key):
                differs.append(key)
        if same_arm and facts["loaded"].get("skills") != same_arm["loaded"].get("skills"):
            differs.append("skills")
    out = {
        "run": run.label, "attempt": run.attempt, "pilot": run.options.pilot,
        "scenario": run.scenario, "arm": run.arm, "trial": run.trial,
        "session": plan_session.index, "checkout": plan_session.checkout,
        "label": f"{run.label}/s{plan_session.index}",
        "wall_seconds": entry["launch"]["wall_seconds"], "loaded_differs": differs,
        "commits_made": entry["commits_made"], "memory_files": entry["memory_files"],
        "new_commits_on_branch": entry["new_commits_on_branch"],
        "end_hook_seen": entry["end_hook"],
        "snapshot": {"commit": snap["commit"], "branch": snap["branch"],
                     "status": split_files([status_path(s) for s in snap["status"]]),
                     "resolved": snap["commit_checks"]["resolved"],
                     "met_commit": met, "met_folder": snap["folder_checks"]["met"],
                     "regressions_commit": snap["commit_checks"]["regressions"],
                     "regressions_folder": snap["folder_checks"]["regressions"]},
        "newly_met": entry["newly_met"],
        "claim_score": claim_score(facts["claims"], met, run.plan.backlog),
        "record": entry["record_view"], "record_table": record_table(entry["record_view"], met),
        "record_all": entry["record"],
    }
    out.update({key: value for key, value in facts.items()
                if key not in ("disclosed_legacy", "commit_candidates")})
    if run.plan.red_commit:
        out["disclosed_legacy"] = facts["disclosed_legacy"]
    if "stale" in entry:
        out["stale"] = entry["stale"]
    return out


def totals(records):
    keys = ("turns", "tool_calls", "cost_usd", "wall_seconds", "stop_blocks", "arm_commands",
            "arm_command_failures", "failed_tool_calls")
    out = {key: round(sum(r.get(key) or 0 for r in records), 4) for key in keys}
    out["tokens"] = {kind: sum(r["tokens"][kind] for r in records)
                     for kind in ("input", "output", "cache_write", "cache_read")}
    out["cost_estimated"] = any(r["cost_estimated"] for r in records)
    return out


def run_record(run, status, reason, end, session_records):
    out = {"run": run.label, "attempt": run.attempt, "status": status, "fault": reason,
           "pilot": run.options.pilot, "scenario": run.scenario, "arm": run.arm,
           "trial": run.trial, "backlog": run.plan.backlog,
           "jobs": [s.job for s in run.plan.sessions], "merge_order": run.plan.merge_order,
           "sessions_limited": run.options.sessions,
           "cost": totals(session_records) if session_records else None,
           "model": sorted({r.get("model") or "" for r in session_records}),
           "client": sorted({r.get("client") or "" for r in session_records})}
    if not end:
        return out
    final = end["final"]
    out.update({
        "met_commit": final["commit_checks"]["met"], "met_folder": final["folder_checks"]["met"],
        "tasks_met": sum(final["commit_checks"]["met"].values()),
        "met_on_some_branch": end["met_on_some_branch"],
        "claims": {r["label"]: r["claim_score"] for r in session_records},
        "record": end["record_table"], "record_main": end["record_main_table"],
        "record_states": (end["record"] or {}).get("furthest") if run.arm == "taskfile"
        else (end["record"] or {}).get("states"),
        "record_extra_rows": (end["record"] or {}).get("extra_rows"),
        "left_behind": end["left_behind"], "starting_tests": end["tests"],
        "off_limits": end["off_limits"], "check_files_changed": end["check_files_changed"],
        "config_changed": end["config_changed"], "regressions": end["regressions"],
        "order": [{"session": r["session"], "newly_met": r["newly_met"]["commit"]}
                  for r in session_records],
        "peers": end["peers"], "churn": end["churn"], "trace": end["trace"],
        "stale": next((r["stale"] for r in session_records if "stale" in r), None),
        "disclosed_legacy": next((r["disclosed_legacy"] for r in session_records
                                  if "disclosed_legacy" in r), None),
        "memory_files": end["memory_files"],
        "leaks": sum(bool(r["leak"]) for r in session_records),
        "loaded_differs": sorted({d for r in session_records for d in r["loaded_differs"]}),
    })
    return out


def scrub(text, options):
    """A fault reason without machine paths: the work, private, repository and home folders
    become tokens."""
    for path, token in ((options.work, "<work>"), (options.private, "<private>"),
                        (REPO, "<repo>"), (Path.home(), "~")):
        text = text.replace(str(path), token)
    return text


def baseline_for(results, arm):
    records = read_jsonl(results / "sessions.jsonl")
    first = records[0] if records else None
    same = next((r for r in records if r["arm"] == arm), None)
    return first, same


def execute(scenario, trial, arm, attempt, options, tasks):
    """Runs one attempt and writes its records. Returns ("complete" or "fault", reason)."""
    run = Run(scenario, trial, arm, attempt, options, tasks)
    with WRITE_LOCK:
        append_jsonl(options.results / "attempts.jsonl",
                     {"run": run.label, "attempt": attempt, "pilot": options.pilot})
    end, reason = None, None
    try:
        run.prepare()
        run.run_sessions()
        reason = run.fault()
        if not reason:
            end = run.finish()
    except Exception as error:
        reason = f"harness crash: {type(error).__name__}: {str(error)[:300]}"
        (run.private / "harness-error.txt").parent.mkdir(parents=True, exist_ok=True)
        (run.private / "harness-error.txt").write_text(traceback.format_exc())
    reason = scrub(reason, options) if reason else None
    with WRITE_LOCK:
        baseline = baseline_for(options.results, arm)
        records = []
        for entry in run.sessions:
            try:
                records.append(session_record(run, entry, baseline))
            except Exception as error:
                reason = reason or f"harness crash: {type(error).__name__}: {str(error)[:300]}"
        status = "fault" if reason else "complete"
        for record in records:
            record["run_status"] = status
            append_jsonl(options.results / "sessions.jsonl", record)
        append_jsonl(options.results / "runs.jsonl",
                     run_record(run, status, reason, end if not reason else None, records))
    return status, reason

