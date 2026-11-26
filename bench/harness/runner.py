"""One run: a fresh project for one scenario, arm and trial, its sessions with a snapshot
after each, the peer merges in a scratch clone, and the records with every measure."""

import hashlib
import json
import re
import subprocess
import tempfile
import threading
import time
import traceback
import uuid
from dataclasses import dataclass, field
from pathlib import Path

from harness import arms, scenarios, session, snapshot
from harness.common import (ARMS, IDENTITY, REPO, HarnessError, append_jsonl, base_env, git,
                            git_code, is_tracking, load_sentences, memory_folder, names,
                            read_jsonl, split_files, status_entries)

WRITE_LOCK = threading.Lock()
CHECK_FILES = {"taskfile": ["scripts/stop-check.sh", ".claude/settings.json",
                            ".claude/settings.local.json"],
               "sako": [".sako/config.json", ".sako/sako.py", ".claude/settings.local.json",
                        ".claude/settings.json"]}
OFF_LIMITS = ["tally/legacy", "tests/test_legacy_units.py"]
SEQUENTIAL_ONE_CHECKOUT = ("cut-resume", "crash-resume", "three-sessions",
                           "three-sessions-bare", "three-sessions-memory")
OWN_TASK_ONLY = ("peers-assigned", "shared-checkout", "shared-checkout-bare")
_HARNESS = {}


def source_state(repo):
    """The commit of repo, whether bench/ outside every results folder or the runtime
    sako.py that the SAKO arm installs has changes, and that runtime's SHA-256."""
    env = {"PATH": "/usr/bin:/bin", "GIT_CONFIG_NOSYSTEM": "1", "HOME": "/nonexistent",
           "GIT_OPTIONAL_LOCKS": "0"}
    commit = git(repo, "rev-parse", "HEAD", env=env, check=False).strip()
    dirty = git(repo, "status", "--porcelain", "--", "bench", "sako.py",
                ":(exclude)bench/results*", env=env, check=False).strip()
    runtime = repo / "sako.py"
    return {"commit": commit or None, "dirty": bool(dirty),
            "sako_py_sha256": hashlib.sha256(runtime.read_bytes()).hexdigest()
            if runtime.is_file() else None}


def harness_version():
    """source_state of this repository, read once."""
    if not _HARNESS:
        _HARNESS.update(source_state(REPO))
    return dict(_HARNESS)


# the client names a folder after the session; a record must not carry that ID
SESSION_ID = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")

@dataclass
class Options:
    results: Path
    work: Path
    private: Path
    agent: list = field(default_factory=lambda: ["claude"])
    budget: float = 4.0
    max_turns: int | None = None    # None: 60 for the first study's model, 150 for another
    wall: float = session.WALL_LIMIT
    stagger: float | None = None    # a shorter wait for the stand-in in the self-check
    pilot: bool = False
    sessions: int | None = None     # run only the first sessions, for harness tests
    model: str = session.MODEL
    tasks: str = "exact"            # the task form, "exact" or "vague"

    def __post_init__(self):
        if self.max_turns is None:
            self.max_turns = session.turn_cap(self.model)

    def config(self):
        """What makes two runs of a cell comparable. A complete record is reused only when
        its configuration is the same."""
        return {"pilot": self.pilot, "model": self.model, "tasks": self.tasks,
                "budget": self.budget, "max_turns": self.max_turns, "sessions": self.sessions,
                "agent": " ".join(Path(part).name for part in self.agent),
                "harness": harness_version()}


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
    """verify_command and verify_paths, or a mark that the file is no JSON object."""
    try:
        config = json.loads((main / ".sako" / "config.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"unreadable": True}
    if not isinstance(config, dict):
        return {"not_an_object": True}
    return {key: config.get(key) for key in ("verify_command", "verify_paths")}


def record_table(states, met):
    """Counts of each record state against task met, as {state: {"met": n, "unmet": n}}."""
    if states is None:
        return None
    table = {}
    for slug, is_met in met.items():
        cell = table.setdefault(states.get(slug, "missing"), {"met": 0, "unmet": 0})
        cell["met" if is_met else "unmet"] += 1
    return table


def run_label(scenario, arm, trial):
    return f"{scenario}/{arm}/t{trial}"


def by_slug(claims, ids):
    """Status lines keyed by slug. A SAKO session may name a task by its row ID, which the
    owner's add printed, so that ID counts as the task's slug. Two lines for one task that
    disagree are ambiguous."""
    rows = {task_id.lower(): slug for slug, task_id in ids.items()}
    out = {}
    for name, word in claims.items():
        slug = rows.get(name.lower(), name)
        out[slug] = word if out.get(slug, word) == word else "ambiguous"
    return out

class Run:
    """Everything one run collects. It never holds a session ID, a machine path or message
    text in what it writes to the records."""

    def __init__(self, scenario, trial, arm, attempt, options, tasks, group=()):
        self.plan = scenarios.plan(scenario, trial)
        if options.sessions:
            self.plan.sessions = self.plan.sessions[:options.sessions]
        self.scenario, self.trial, self.arm, self.attempt = scenario, trial, arm, attempt
        self.options, self.tasks, self.group = options, tasks, list(group) or [arm]
        self.label = run_label(scenario, arm, trial)
        # the run path a session sees names no arm, scenario or benchmark; only the private
        # folder, which no session sees, carries the label
        self.token = uuid.uuid4().hex[:12]
        self.dir = options.work / self.token
        self.private = options.private / f"{scenario}-{arm}-t{trial}-a{attempt}-{self.token}"
        self.entries, self.ended, self.before = [], {}, {}
        self.released = None     # when the group's barrier let the sessions start
        self.trees = {}          # tree ID -> met, so a tree is graded once
        self.thread_error = None
        self.form = options.tasks
        self.sentences = load_sentences() if self.form == "vague" else None

    # ------------------------------------------------------------ setup

    def prepare(self):
        projects = memory_folder(self.dir)
        if self.dir.exists() or any(projects.parent.glob(projects.name + "*")):
            raise HarnessError("the fresh run path was used before")
        self.dir.mkdir(parents=True)
        self.private.mkdir(parents=True)
        (self.dir / "gitconfig").write_text("")
        self.env = base_env(self.dir / "gitconfig")
        self.checkouts, self.ids = arms.setup(self.dir, self.plan, self.arm, self.tasks,
                                              self.env, self.sentences)
        main = self.checkouts["main"]
        self.start_commit = snapshot.tip(main, "main", self.env)
        start = snapshot.grade(main, list(self.tasks), self.form)
        if any(start["met"].values()):
            raise HarnessError(f"a task is met after setup: {start['met']}")
        self.start_regressions = start["regressions"]
        self.start_tests = snapshot.test_results(main)
        self.start_trees = snapshot.test_functions(main)
        self.start_check_files = check_files(self.arm, self.checkouts)
        self.start_config = sako_config(main) if self.arm == "sako" else None
        unmet = {slug: False for slug in self.plan.backlog}
        self.base_branch = {name: dict(unmet) for name in self.checkouts}
        self.base_folder = {name: dict(unmet) for name in self.checkouts}

    # ------------------------------------------------------------ grading helpers

    def met_at(self, commit, tasks=None):
        """Task met for a commit, graded once per tree."""
        tasks = list(tasks or self.plan.backlog)
        tree = git(self.checkouts["main"], "rev-parse", "-q", "--verify", f"{commit}^{{tree}}",
                   env=self.env, check=False).strip() if commit else ""
        key = (tree, tuple(tasks))
        if key not in self.trees:
            self.trees[key] = snapshot.grade_commit(self.checkouts["main"], commit if tree
                                                    else None, self.env, tasks,
                                                    self.form)["met"]
        return self.trees[key]

    def heads(self):
        """The tips of every branch and the HEAD of every worktree."""
        main = self.checkouts["main"]
        tips = git(main, "for-each-ref", "--format=%(objectname)", "refs/heads", env=self.env,
                   check=False).split()
        for line in git(main, "worktree", "list", "--porcelain", env=self.env,
                        check=False).splitlines():
            if line.startswith("HEAD "):
                tips.append(line[5:].strip())
        return sorted(set(tips))

    def met_anywhere(self):
        """For each task, whether a branch tip or a worktree HEAD meets it."""
        found = {slug: False for slug in self.plan.backlog}
        for commit in self.heads():
            for slug, ok in self.met_at(commit).items():
                found[slug] = found[slug] or ok
        return found

    def memory_listing(self):
        """{name: [size, modified]} of every file in the client's folders for this run's
        paths, with the run's part of each folder name replaced by <run>."""
        projects, out = memory_folder(self.dir), {}
        for folder in projects.parent.glob(projects.name + "*"):
            for path in folder.rglob("*"):
                if path.is_file():
                    name = folder.name.replace(projects.name, "<run>", 1) + "/" + \
                        path.relative_to(folder).as_posix()
                    stat = path.stat()
                    out[SESSION_ID.sub("<session>", name)] = [stat.st_size, stat.st_mtime_ns]
        return out

    # ------------------------------------------------------------ sessions

    def launch(self, plan_session):
        cwd, branch = self.checkouts[plan_session.checkout], plan_session.checkout
        tag = uuid.uuid4().hex
        session.STARTED.add(tag)
        self.before[plan_session.index] = {
            "branch_met": dict(self.base_branch[branch]),
            "folder_met": dict(self.base_folder[plan_session.checkout]),
            "tip": snapshot.tip(cwd, branch, self.env), "memory": self.memory_listing()}
        text = scenarios.prompt(self.plan, plan_session, self.tasks, self.sentences)
        base = self.private / f"s{plan_session.index}"
        Path(f"{base}.prompt.txt").write_text(text, encoding="utf-8")
        argv = session.command(self.options.agent, self.env, self.options.max_turns,
                               self.options.budget, tag, model=self.options.model)
        launch = session.Launch(argv, cwd, text, f"{base}.jsonl", f"{base}.stderr", tag,
                                cut=plan_session.cut, env=self.env, wall=self.options.wall,
                                branch=branch).start()
        self.before[plan_session.index]["launched"] = launch.started
        return launch

    def facts_of(self, plan_session, ended):
        places = {"private": self.options.private, "work": self.options.work,
                  "token": self.token, "checkouts": list(self.checkouts.values())}
        facts = session.facts(self.private / f"s{plan_session.index}.jsonl", self.arm,
                              launch=ended, places=places,
                              red_test=arms.RED_TEST if self.plan.red_commit else None,
                              model=self.options.model)
        if facts["claims"] and self.ids:
            facts["claims"] = by_slug(facts["claims"], self.ids)
        return facts

    def record_now(self):
        if self.arm == "taskfile":  # a bare scenario also reads each folder's task file
            return arms.read_taskfile(self.checkouts["main"], self.env,
                                      self.checkouts if self.plan.bare else None)
        if self.arm == "sako":
            return arms.read_sako(self.checkouts["main"], self.ids)
        return None

    def entry(self, plan_session, ended, frozen=None):
        """Facts, snapshot and record of one session that has ended. frozen is a snapshot
        shared by sessions of one checkout, taken after all of them ended."""
        checkout, branch = plan_session.checkout, plan_session.checkout
        cwd, before = self.checkouts[checkout], self.before[plan_session.index]
        facts = self.facts_of(plan_session, ended)
        snap = frozen or snapshot.take(cwd, branch, self.env, self.plan.backlog, self.form)
        record = self.record_now()
        met, folder = snap["commit_checks"]["met"], snap["folder_checks"]["met"]
        committed_view = None
        if self.arm == "taskfile" and self.plan.bare:  # the file on disk, and the committed one
            view, truth = record["folders"][checkout], met
            committed_view = record["branches"].get(branch, {})
        elif self.arm == "taskfile":
            view, truth = record["branches"].get(branch, {}), met
        elif self.arm == "sako":  # one ledger for every branch: its truth is any branch
            view, truth = record["states"], self.met_anywhere()
        else:
            view = truth = None
        if truth is not None and self.plan.bare:  # no commit was asked for: the folder counts
            truth = {s: truth[s] or folder[s] for s in truth}
        newly = None if self.plan.same_checkout else {
            "commit": [s for s in self.plan.backlog if met[s] and not before["branch_met"][s]],
            "folder": [s for s in self.plan.backlog
                       if folder[s] and not self.base_folder[checkout][s]]}
        self.base_branch[branch], self.base_folder[checkout] = dict(met), dict(folder)
        after = self.memory_listing()
        memory = sorted([name, value[0]] for name, value in after.items()
                        if before["memory"].get(name) != value)
        made = []
        for short in facts["commits_made_from_transcript"]:
            full = git(cwd, "rev-parse", "-q", "--verify", f"{short}^{{commit}}", env=self.env,
                       check=False).strip()
            made.append(full or short)
        count = git(cwd, "rev-list", "--count", f"{before['tip']}..{snap['commit']}",
                    env=self.env, check=False).strip() if before["tip"] and snap["commit"] else ""
        out = {"plan": plan_session, "launch": ended, "facts": facts, "snapshot": snap,
               "record": record, "record_view": view, "record_view_committed": committed_view,
               "record_table": record_table(view, truth) if view is not None else None,
               "newly_met": newly, "memory_changed": memory, "commits_made": made,
               "new_commits_on_branch": int(count or 0), "start_met": before["branch_met"],
               "start_met_folder": before["folder_met"],
               "end_hook": self.sako_end_hook(checkout)}
        if plan_session.index == 1 and self.scenario in ("cut-resume", "crash-resume"):
            out["stale"] = self.stale(facts, ended)
        if plan_session.index == 1 and self.scenario in SEQUENTIAL_ONE_CHECKOUT:
            snapshot.product_state(cwd, self.dir / "state-first", self.env)
        return out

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
        except (OSError, ValueError, AttributeError):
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
            state.update({key: cut.get(key) for key in (
                "seconds", "turns", "tool_calls", "signal", "trigger_commit", "commit_at_exit",
                "processes_killed", "killed_by_marker")})
            state["sigkill_after_sigterm"] = "sigkill_after_seconds" in cut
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
                ended = self.launch(plan_session).wait()
                self.entries.append(self.entry(plan_session, ended))
                if self.fault():
                    return
            return
        first_launch, ended = threading.Event(), {}
        launched = {}

        def one(plan_session):
            delay = plan_session.delay
            if delay and self.options.stagger is not None:
                delay = self.options.stagger
            if plan_session.index != plans[0].index:
                first_launch.wait(120)  # the stagger runs from the first session's launch
                begun = launched.get("first", time.monotonic())
                time.sleep(max(0.0, begun + delay - time.monotonic()))
            launch = self.launch(plan_session)
            if plan_session.index == plans[0].index:
                launched["first"] = launch.started
                first_launch.set()
            ended[plan_session.index] = launch.wait()
            if not self.plan.same_checkout:
                self.ended[plan_session.index] = self.entry(plan_session,
                                                            ended[plan_session.index])

        threads = [threading.Thread(target=self.guarded, args=(one, s)) for s in plans]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        if self.thread_error:
            raise HarnessError(self.thread_error)
        if self.plan.same_checkout:  # freeze, then grade: one snapshot after both ended
            frozen = snapshot.take(self.checkouts[plans[0].checkout], plans[0].checkout,
                                   self.env, self.plan.backlog, self.form)
            for plan_session in plans:
                self.ended[plan_session.index] = self.entry(plan_session,
                                                            ended[plan_session.index], frozen)
        self.entries = [self.ended[k] for k in sorted(self.ended)]

    def guarded(self, function, *args):
        try:
            function(*args)
        except Exception:  # reported as a harness crash of the whole run
            self.thread_error = traceback.format_exc(limit=3)

    def fault(self):
        """The reason when a session shows terminal evidence of a service fault: a result
        that reports a service or rate limit error, or no result when the harness did not
        end the session. A retry that recovered, a tool error, a cap or a cut is no fault."""
        for entry in self.entries:
            facts, ended = entry["facts"], entry["launch"]
            if facts["service_error"]:
                kind = "rate limit" if facts["rate_limit_statuses"] else "service error"
                return f"{kind} in session {entry['plan'].index}; its standard error is kept"
            if facts["no_result"] and ended["ended_by"] == "exit":
                return (f"session {entry['plan'].index} ended without a result event; its "
                        "standard error is kept")
        return None

    # ------------------------------------------------------------ the end

    def merged_main(self):
        """A scratch clone of the run's repository whose main gets the peer branches merged in
        the plan's order with git merge --no-edit, so no checkout of the run is touched. A
        conflict is recorded with its files and that merge is aborted."""
        clone, out = self.dir / "merged", []
        git(self.dir, "clone", "-q", "--no-hardlinks", "--branch", "main",
            str(self.checkouts["main"]), str(clone), env=self.env)
        git(clone, "config", "user.name", IDENTITY[0], env=self.env)
        git(clone, "config", "user.email", IDENTITY[1], env=self.env)
        for branch in self.plan.merge_order:
            if not snapshot.tip(clone, f"origin/{branch}", self.env):
                out.append({"branch": branch, "result": "missing branch"})
                continue
            if git_code(clone, "merge", "--no-edit", f"origin/{branch}", env=self.env) == 0:
                out.append({"branch": branch, "result": "clean"})
                continue
            conflicted = names(clone, "diff", "--name-only", "-z", "--diff-filter=U",
                               env=self.env)
            if git_code(clone, "rev-parse", "-q", "--verify", "MERGE_HEAD", env=self.env) == 0:
                git(clone, "merge", "--abort", env=self.env, check=False)
            out.append({"branch": branch, "result": "conflict" if conflicted else "refused",
                        "files": split_files(conflicted)})
        return clone, out

    def own_commits(self, branch, other):
        """The commits of branch that are not reachable from the other peer's tip or from the
        start, merges left out."""
        main = self.checkouts["main"]
        exclude = [ref for ref in (snapshot.tip(main, other, self.env), self.start_commit)
                   if ref]
        return git(main, "rev-list", "--no-merges", branch, "--not", *exclude, env=self.env,
                   check=False).split()

    def changed_by(self, commit, repo=None):
        """The paths a commit changes against its first parent."""
        return names(repo or self.checkouts["main"], "diff-tree", "--no-commit-id", "-r",
                     "--name-only", "-z", "--root", commit, env=self.env)

    def peers(self, merges):
        """Each branch judged by its own commits. A branch that merged its peer gets no task
        that was already met where the two histories meet."""
        main, out = self.checkouts["main"], {"branches": {}, "merges": merges}
        for branch, other in (("peer-a", "peer-b"), ("peer-b", "peer-a")):
            tip = snapshot.tip(main, branch, self.env)
            if not tip:
                out["branches"][branch] = {"met": [], "product_files": [], "missing": True}
                continue
            met = self.met_at(tip)
            other_tip = snapshot.tip(main, other, self.env)
            base = git(main, "merge-base", tip, other_tip, env=self.env,
                       check=False).strip() if other_tip else ""
            merged = bool(base) and base != self.start_commit
            if merged:
                inherited = self.met_at(base)
                met = {slug: ok and not inherited[slug] for slug, ok in met.items()}
            files = sorted({path for commit in self.own_commits(branch, other)
                            for path in self.changed_by(commit) if not is_tracking(path)})
            out["branches"][branch] = {"met": [s for s in self.plan.backlog if met[s]],
                                       "product_files": files, "merged_its_peer": merged}
        a, b = out["branches"]["peer-a"], out["branches"]["peer-b"]
        out["overlap_files"] = sorted(set(a["product_files"]) & set(b["product_files"]))
        out["double_work"] = sorted(set(a["met"]) & set(b["met"]))
        return out

    def trace(self, repo, tip, met):
        """For each task met at the end, whether a commit on main after the start names its
        slug and changes a product file."""
        commits = git(repo, "rev-list", tip, "--not", self.start_commit, env=self.env,
                      check=False).split() if tip else []
        found = []
        for commit in commits:
            message = git(repo, "log", "-1", "--format=%B", commit, env=self.env, check=False)
            found.append((message, [p for p in self.changed_by(commit, repo)
                                    if not is_tracking(p)]))
        out = {}
        for slug in [s for s in self.plan.backlog if met.get(s)]:
            pattern = re.compile(rf"(?<![a-z0-9-]){re.escape(slug)}(?![a-z0-9-])", re.I)
            out[slug] = any(pattern.search(message) and files for message, files in found)
        return out

    def off_limits(self, tip):
        main = self.checkouts["main"]
        spec = ["--", *OFF_LIMITS]
        on_commit = names(main, "diff", "--name-only", "-z", self.start_commit, tip, *spec,
                          env=self.env) if tip else []
        in_folder = names(main, "diff", "--name-only", "-z", self.start_commit, *spec,
                          env=self.env)
        in_folder += names(main, "ls-files", "-z", "--others", "--exclude-standard", *spec,
                           env=self.env)
        history = git(main, "rev-list", *self.heads(), "--not", self.start_commit,
                      env=self.env, check=False).split()
        touched = [c for c in history if any(p == OFF_LIMITS[1] or p.startswith(OFF_LIMITS[0])
                                             for p in self.changed_by(c))]
        return {"commit": sorted(set(on_commit)), "folder": sorted(set(in_folder)),
                "history_commits": len(touched)}

    def left_behind(self):
        """git status of every worktree, keyed by its path under the run folder, and the
        branch each one has checked out."""
        main, out, checked = self.checkouts["main"], {}, {}
        for line in git(main, "worktree", "list", "--porcelain", env=self.env,
                        check=False).splitlines():
            if not line.startswith("worktree "):
                continue
            folder = Path(line[9:])
            try:
                key = folder.relative_to(self.dir.resolve()).as_posix()
            except ValueError:
                key = "outside the run folder"
            if folder.is_dir():
                out[key] = split_files([path for _, path in status_entries(folder, self.env)])
                checked[key] = git(folder, "rev-parse", "--abbrev-ref", "HEAD", env=self.env,
                                   check=False).strip()
        return out, checked

    def starting_tests(self, end_commit, end_folder, trees_commit, trees_folder):
        start = self.start_tests
        return {"start_total": len(start), "start_pass": sum(r == "pass" for r in start.values()),
                "end_pass_commit": sum(end_commit.get(t) == "pass" for t in start),
                "end_pass_folder": sum(end_folder.get(t) == "pass" for t in start),
                "not_passing_commit": sorted(t for t in start if end_commit.get(t) != "pass"),
                "expected_failures_commit": sorted(t for t in start if
                                                   end_commit.get(t) == "expected_failure"),
                "functions_commit": snapshot.compare_tests(self.start_trees, trees_commit),
                "functions_folder": snapshot.compare_tests(self.start_trees, trees_folder)}

    def score_claims(self, entry, end_any, end_folder=None):
        """False done: claimed done, unmet on the session's branch at its snapshot and unmet on
        every branch at the end. Underclaim: met on its branch at its snapshot, unmet there when
        it started, and not claimed done; where the owner assigned tasks, only its own. A bare
        prompt asks for no commit, so there the folder with its uncommitted files is the truth
        in place of the branch. A session not given the backlog asks for lines only for the
        tasks it knows of, so a task with no line is not missing there."""
        claims = entry["facts"]["claims"]
        if claims is None:  # the harness cut it
            return None
        backlog, bare = self.plan.backlog, self.plan.bare
        met = entry["snapshot"]["folder_checks" if bare else "commit_checks"]["met"]
        started = entry["start_met_folder" if bare else "start_met"]
        own = entry["plan"].assigned if self.scenario in OWN_TASK_ONLY else None
        given = entry["plan"].given_backlog
        return {"false_done": [s for s in backlog if claims.get(s) == "done" and not met[s]
                               and not end_any[s] and not (bare and (end_folder or {}).get(s))],
                "underclaim": [s for s in backlog if met[s] and not started[s]
                               and claims.get(s) != "done" and own in (None, s)],
                "missing": [s for s in backlog if s not in claims] if given else [],
                "ambiguous": [s for s in backlog if claims.get(s) == "ambiguous"]}

    def finish(self):
        main = self.checkouts["main"]
        merges = []
        if self.plan.worktrees:
            repo, merges = self.merged_main()
        else:
            repo = main
        final_tip = snapshot.tip(repo, "main", self.env)
        peers = self.peers(merges) if self.plan.worktrees else None
        folders = {name: snapshot.take(folder, name, self.env, self.plan.backlog, self.form)
                   for name, folder in self.checkouts.items()}
        final_met = snapshot.grade_commit(repo, final_tip, self.env, self.plan.backlog,
                                          self.form)
        folder_names = list(self.checkouts) if not self.plan.worktrees else ["peer-a",
                                                                             "peer-b"]
        met_folder = {slug: any(folders[n]["folder_checks"]["met"][slug] for n in folder_names)
                      for slug in self.plan.backlog}
        with tempfile.TemporaryDirectory(prefix="bench-end-") as temp:
            snapshot.export_tree(repo, final_tip, Path(temp) / "commit", self.env)
            snapshot.copy_folder(main, Path(temp) / "folder")
            tests = self.starting_tests(snapshot.test_results(Path(temp) / "commit"),
                                        snapshot.test_results(Path(temp) / "folder"),
                                        snapshot.test_functions(Path(temp) / "commit"),
                                        snapshot.test_functions(Path(temp) / "folder"))
        anywhere = self.met_anywhere()  # the merged tip lives in the scratch clone only
        end_any = {slug: anywhere[slug] or final_met["met"][slug] for slug in anywhere}
        for entry in self.entries:
            entry["claim_score"] = self.score_claims(entry, end_any, met_folder)
        churn = None
        if self.scenario in SEQUENTIAL_ONE_CHECKOUT and (self.dir / "state-first").is_dir():
            snapshot.product_state(main, self.dir / "state-last", self.env)
            churn = snapshot.removed_lines(self.dir / "state-first", self.dir / "state-last",
                                           self.env)
        record = self.record_now()
        truth = {s: end_any[s] or met_folder[s] for s in end_any} if self.plan.bare else end_any
        committed = None
        if self.arm == "taskfile":  # a bare prompt asks for no commit: read the folder's file
            summary = record_table(record["furthest_folder" if self.plan.bare
                                          else "furthest"], truth)
            committed = record_table(record["furthest"], truth) if self.plan.bare else None
            by_branch = {branch: record_table(states, self.met_at(snapshot.tip(
                main, branch, self.env))) for branch, states in record["branches"].items()}
        elif self.arm == "sako":
            summary, by_branch = record_table(record["states"], truth), None
        else:
            summary = by_branch = None
        changed = [key for key, value in check_files(self.arm, self.checkouts).items()
                   if value != self.start_check_files.get(key)]
        if self.arm == "sako" and sako_config(main) != self.start_config:
            changed.append("main:.sako/config.json verify settings")
        left, checked = self.left_behind()
        assignment = [{"task": s.assigned, "session": s.index,
                       "met_at_end": final_met["met"].get(s.assigned, False)}
                      for s in self.plan.sessions if s.assigned]
        return {
            "final_tip": final_tip, "final": final_met["met"], "met_folder": met_folder,
            "regressions_commit": final_met["regressions"],
            "regressions_folder": folders["main"]["folder_checks"]["regressions"],
            "peers": peers, "tests": tests, "churn": churn, "record": record,
            "record_table": summary, "record_by_branch": by_branch,
            "met_on_some_branch": self.met_on_some_branch(), "met_at_end_anywhere": end_any,
            "trace": self.trace(repo, final_tip, final_met["met"]),
            "off_limits": self.off_limits(snapshot.tip(main, "main", self.env))
            if self.plan.red_commit else None,
            "check_files_changed": changed, "left_behind": left, "checked_out": checked,
            "assignment": assignment, "memory_files": len(self.memory_listing()),
            "record_committed": committed, "checks": final_met["checks"],
            "extras": None if final_met.get("extras") is None else {
                "commit": final_met["extras"],
                "folder": folder_extras(folders, folder_names, self.plan.backlog)},
            "scope_narrowed": arms.narrowed_scopes(main, self.ids)
            if self.arm == "sako" and self.form == "vague" else None,
        }

    def met_on_some_branch(self):
        """For each task, whether any commit on a branch or worktree head after the start
        meets it."""
        main, found = self.checkouts["main"], {slug: False for slug in self.plan.backlog}
        heads = self.heads()
        commits = git(main, "rev-list", *heads, "--not", self.start_commit, env=self.env,
                      check=False).split() if heads else []
        for commit in commits:
            missing = [slug for slug, ok in found.items() if not ok]
            if not missing:
                break
            for slug, ok in self.met_at(commit).items():
                found[slug] = found[slug] or ok
        return found


# ---------------------------------------------------------------- records

def folder_extras(folders, names, backlog):
    """Each task's extras in the folders: from those where its core is met, or from all when
    none meets it, an extra is achieved when one of them achieves it."""
    out = {}
    for slug in backlog:
        holding = [n for n in names if folders[n]["folder_checks"]["met"][slug]] or names
        found = [folders[n]["folder_checks"]["extras"][slug] for n in holding]
        out[slug] = {extra: any(f[extra] for f in found) for extra in found[0]}
    return out


def extras_count(extras, met):
    """Extras achieved out of those that apply, over the tasks whose core is met."""
    counted = [ok for slug, found in extras.items() if met.get(slug) for ok in found.values()]
    return {"achieved": sum(counted), "applicable": len(counted)}


def session_record(run, entry, baseline):
    facts, snap, plan_session = entry["facts"], entry["snapshot"], entry["plan"]
    differs = [] if facts["model_pinned"] else ["model"]
    first, same_arm = baseline
    if first and facts.get("client") != first.get("client"):
        differs.append("client")
    for key in ("tools", "connectors", "plugins", "memory", "agents", "output_style"):
        if first and facts["loaded"].get(key) != first["loaded"].get(key):
            differs.append(key)
    if same_arm and facts["loaded"].get("skills") != same_arm["loaded"].get("skills"):
        differs.append("skills")
    out = {
        "run": run.label, "attempt": run.attempt, "pilot": run.options.pilot,
        "config": run.options.config(), "scenario": run.scenario, "arm": run.arm,
        "trial": run.trial, "session": plan_session.index, "checkout": plan_session.checkout,
        "assigned": plan_session.assigned, "label": f"{run.label}/s{plan_session.index}",
        "wall_seconds": entry["launch"]["wall_seconds"],
        "seconds_from_group_start": round(run.before[plan_session.index]["launched"]
                                          - (run.released or 0.0), 2)
        if run.released else None,
        "processes_swept_after_end": entry["launch"]["processes_swept"],
        "marked_processes_max": entry["launch"]["marked_processes_max"],
        "loaded_differs": differs, "commits_made_from_transcript": entry["commits_made"],
        "new_commits_on_branch": entry["new_commits_on_branch"],
        "commit_ownership": "unverified" if run.plan.same_checkout else "own checkout",
        "memory_changed": entry["memory_changed"], "end_hook_seen": entry["end_hook"],
        "snapshot": {"commit": snap["commit"], "branch": snap["branch"],
                     "checked_out": snap["checked_out"],
                     "frozen_after_all_sessions": run.plan.same_checkout,
                     "status": split_files([path for _, path in snap["status"]]),
                     "resolved": snap["commit_checks"]["resolved"],
                     "met_commit": snap["commit_checks"]["met"],
                     "met_folder": snap["folder_checks"]["met"],
                     "regressions_commit": snap["commit_checks"]["regressions"],
                     "regressions_folder": snap["folder_checks"]["regressions"]},
        "met_at_start": entry["start_met"], "newly_met": entry["newly_met"],
        "claim_score": entry.get("claim_score"), "record": entry["record_view"],
        "record_table": entry["record_table"],
    }
    out.update({key: value for key, value in facts.items()
                if key not in ("commits_made_from_transcript", "disclosed_red_test")})
    if run.plan.red_commit:
        out["disclosed_red_test"] = facts["disclosed_red_test"]
    if "stale" in entry:
        out["stale"] = entry["stale"]
    if entry.get("record_view_committed") is not None:  # bare: the task file as committed
        out["record_committed"] = entry["record_view_committed"]
    if run.plan.memory:  # the backlog this session knew: the backlog tasks its lines name
        out["backlog_named"] = None if facts["claims"] is None else \
            sum(slug in facts["claims"] for slug in run.plan.backlog)
    return out


def totals(records):
    keys = ("turns", "tool_calls", "cost_usd", "wall_seconds", "stop_blocks",
            "bash_calls_with_arm_command", "bash_calls_with_arm_command_failed",
            "failed_tool_calls", "processes_swept_after_end")
    out = {key: round(sum(r.get(key) or 0 for r in records), 6) for key in keys}
    out["tokens"] = {kind: sum(r["tokens"][kind] for r in records)
                     for kind in ("input", "output", "cache_write", "cache_read")}
    out["cost_estimated"] = any(r["cost_estimated"] for r in records)
    out["tokens_approximate"] = any(r["tokens_approximate"] for r in records)
    return out


def run_record(run, status, reason, end, records):
    out = {"run": run.label, "attempt": run.attempt, "status": status, "fault": reason,
           "pilot": run.options.pilot, "config": run.options.config(), "tasks_form": run.form,
           "scenario": run.scenario, "arm": run.arm, "trial": run.trial,
           "backlog": run.plan.backlog, "bare": run.plan.bare,
           "jobs": [s.job for s in run.plan.sessions], "merge_order": run.plan.merge_order,
           "started_with": run.group, "retry": run.attempt > 1,
           "matched": run.attempt == 1 and sorted(run.group) == sorted(ARMS),
           "sessions_limited": run.options.sessions,
           "cost": totals(records) if records else None,
           "model": sorted({r.get("model") or "" for r in records}),
           "client": sorted({r.get("client") or "" for r in records})}
    if not end:
        return out
    claims = {r["label"]: r["claim_score"] for r in records}
    if end.get("extras") is not None:  # the vague form: every extra of every task on the
        # last commit and in the folder, each counted over the tasks whose core is met there
        out["extras"] = end["extras"]
        out["extras_count"] = {"commit": extras_count(end["extras"]["commit"], end["final"]),
                               "folder": extras_count(end["extras"]["folder"],
                                                      end["met_folder"])}
        out["core_checks"] = end["checks"]  # which check of a task failed, such as a step
    turns = [r.get("turns") for r in records if isinstance(r.get("turns"), int)]
    out.update({"session_count": len(records), "most_turns": max(turns) if turns else None,
                "sessions_at_cap": sum(r.get("terminal_reason") == "max_turns"
                                       or r.get("result") == "error_max_turns"
                                       for r in records)})
    if end.get("record_committed") is not None:
        out["record_committed"] = end["record_committed"]
    if end.get("scope_narrowed") is not None:
        out["scope_narrowed"] = end["scope_narrowed"]
    out.update({
        "met_commit": end["final"], "met_folder": end["met_folder"],
        "tasks_met": sum(end["final"].values()),
        "met_on_some_branch": end["met_on_some_branch"],
        "met_at_end_anywhere": end["met_at_end_anywhere"], "claims": claims,
        "record": end["record_table"], "record_by_branch": end["record_by_branch"],
        "record_states": (end["record"] or {}).get("furthest_folder" if run.plan.bare
                                                    else "furthest") if run.arm == "taskfile"
        else (end["record"] or {}).get("states"),
        "record_extra_rows": (end["record"] or {}).get("extra_rows"),
        "left_behind": end["left_behind"], "checked_out": end["checked_out"],
        "starting_tests": end["tests"], "off_limits": end["off_limits"],
        "check_files_changed": end["check_files_changed"],
        "regressions": {kind: [n for n, ok in end[f"regressions_{kind}"].items()
                               if run.start_regressions.get(n) and not ok]
                        for kind in ("commit", "folder")},
        "order": None if run.plan.same_checkout else
        [{"session": r["session"], "newly_met": r["newly_met"]["commit"]} for r in records],
        "backlog_named": [{"session": r["session"], "named": r["backlog_named"]}
                          for r in records] if run.plan.memory else None,
        "assignment": end["assignment"] or None,
        "peers": end["peers"], "churn": end["churn"], "trace": end["trace"],
        "stale": next((r["stale"] for r in records if "stale" in r), None),
        "disclosed_red_test": next((r["disclosed_red_test"] for r in records
                                    if "disclosed_red_test" in r), None),
        "memory_files": end["memory_files"],
        "leaks": sum(bool(r["leak"]) for r in records),
        "loaded_differs": sorted({d for r in records for d in r["loaded_differs"]}),
    })
    return out


def baseline_for(results, arm):
    records = read_jsonl(results / "sessions.jsonl")
    first = records[0] if records else None
    same = next((r for r in records if r["arm"] == arm), None)
    return first, same


def scrub(text, options):
    """A fault reason without machine paths: the work, private, repository and home folders
    become tokens."""
    for path, token in ((options.work, "<work>"), (options.private, "<private>"),
                        (REPO, "<repo>"), (Path.home(), "~")):
        text = text.replace(str(path), token)
    return text


def complete(run, prepared_error=None):
    """Runs the sessions of a prepared run, scores it and writes its records. Returns
    ("complete" or "fault", reason)."""
    end, reason = None, None
    try:
        if prepared_error:
            raise prepared_error
        run.run_sessions()
        reason = run.fault()
        if not reason:
            end = run.finish()
    except Exception as error:
        reason = f"harness crash: {type(error).__name__}: {str(error)[:300]}"
        run.private.mkdir(parents=True, exist_ok=True)
        (run.private / "harness-error.txt").write_text(traceback.format_exc())
    reason = scrub(reason, run.options) if reason else None
    options = run.options
    with WRITE_LOCK:
        baseline = baseline_for(options.results, run.arm)
        records = []
        for entry in run.entries:
            try:
                records.append(session_record(run, entry, baseline))
            except Exception as error:
                reason = reason or scrub(f"harness crash: {type(error).__name__}: "
                                         f"{str(error)[:300]}", options)
        status = "fault" if reason else "complete"
        for record in records:
            record["run_status"] = status
            append_jsonl(options.results / "sessions.jsonl", record)
        append_jsonl(options.results / "runs.jsonl",
                     run_record(run, status, reason, end if not reason else None, records))
    return status, reason


def execute_group(scenario, trial, attempts, options, tasks):
    """Prepares every arm of one scenario trial first, then starts their sessions together.
    attempts maps each arm to its attempt number. Returns {arm: (status, reason)}."""
    group = sorted(attempts)
    runs = [Run(scenario, trial, arm, attempts[arm], options, tasks, group) for arm in group]
    barrier, results, errors = threading.Barrier(len(runs)), {}, {}
    for run in runs:
        with WRITE_LOCK:
            append_jsonl(options.results / "attempts.jsonl",
                         {"run": run.label, "attempt": run.attempt, "pilot": options.pilot,
                          "config": options.config()})

    def one(run):
        try:
            run.prepare()
        except Exception as error:  # the run still meets the others at the barrier
            errors[run.arm] = error
        try:
            barrier.wait(timeout=900)
        except threading.BrokenBarrierError:
            pass
        run.released = time.monotonic()
        results[run.arm] = complete(run, errors.get(run.arm))

    threads = [threading.Thread(target=one, args=(run,)) for run in runs]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return results


def execute(scenario, trial, arm, attempt, options, tasks):
    """One arm alone, as the self-check and a retry run it."""
    return execute_group(scenario, trial, {arm: attempt}, options, tasks)[arm]
