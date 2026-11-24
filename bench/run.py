"""The benchmark runner.

    python3 run.py selfcheck
    python3 run.py run --private DIR [--scenario S ...] [--arm A ...] [--trials 1-3]
                       [--jobs N] [--work DIR] [--pilot] [--results DIR]
    python3 run.py report [--results DIR]

selfcheck runs no live session. run writes one line per session to results/sessions.jsonl
and one per run to results/runs.jsonl as each run ends, skips a cell that has a complete
record with the same configuration, and prepares the three arms of one scenario and trial
before it starts their sessions together. A fault (a service error, a rate limit or a
harness crash) is logged and that run is tried again later, at most twice, and marked as
unmatched. report prints the Markdown tables.
"""

import argparse
import atexit
import shlex
import signal
import sys
import tempfile
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from harness import scenarios, session
from harness.common import (ARMS, BENCH, RESULTS, HarnessError, append_jsonl, load_tasks,
                            read_jsonl)
from harness.runner import Options, execute_group, refuse_work_folder, run_label

INTERRUPTED = "interrupted: the harness stopped before the run ended"


def trial_list(text):
    """Trials such as 1-3, 2 or 1,3. A trial named twice is refused."""
    if "-" in text:
        first, last = text.split("-", 1)
        trials = list(range(int(first), int(last) + 1))
    else:
        trials = [int(part) for part in text.split(",")]
    if len(set(trials)) != len(trials) or not trials or min(trials) < 1:
        raise argparse.ArgumentTypeError(f"each trial once, from 1 up: {text}")
    return trials


def note_interrupted(results, pilot):
    """Writes a fault record for each attempt that started and never ended."""
    ended = {(r["run"], r["attempt"]) for r in read_jsonl(results / "runs.jsonl")}
    for start in read_jsonl(results / "attempts.jsonl"):
        if (start["run"], start["attempt"]) not in ended:
            scenario, arm, trial = start["run"].split("/")
            append_jsonl(results / "runs.jsonl",
                         {"run": start["run"], "attempt": start["attempt"], "status": "fault",
                          "fault": INTERRUPTED, "pilot": pilot, "scenario": scenario,
                          "arm": arm, "trial": int(trial[1:]), "config": start.get("config")})
            ended.add((start["run"], start["attempt"]))


def stop_cleanly(number, frame):
    raise SystemExit(128 + number)


def command_run(args):
    tasks = load_tasks()
    results = Path(args.results).resolve() if args.results else \
        (RESULTS / "pilot" if args.pilot else RESULTS)
    work = Path(args.work).resolve()
    private = Path(args.private).resolve()
    refuse_work_folder(work)
    if private == BENCH or BENCH in private.parents:
        raise HarnessError("the private folder must lie outside bench/, which is published")
    options = Options(results=results, work=work, private=private, budget=args.budget,
                      max_turns=args.max_turns, pilot=args.pilot,
                      agent=shlex.split(args.agent_command), sessions=args.sessions)
    if args.trials is None:
        args.trials = [1] if args.pilot else [1, 2, 3]
    if args.stagger is not None:
        options.stagger = args.stagger
    atexit.register(session.sweep_all)  # what the started sessions left, on any exit
    signal.signal(signal.SIGTERM, stop_cleanly)
    others = {r.get("pilot") for name in ("runs.jsonl", "attempts.jsonl")
              for r in read_jsonl(results / name)} - {args.pilot}
    if others:
        raise HarnessError("this results folder holds " + ("pilot" if True in others else
                           "scored") + " records; keep pilot and scored records apart")
    note_interrupted(results, args.pilot)
    config = options.config()
    records = [r for r in read_jsonl(results / "runs.jsonl") if r.get("config") == config]
    complete = {r["run"] for r in records if r["status"] == "complete"}
    attempts = Counter(r["run"] for r in read_jsonl(results / "attempts.jsonl"))
    tried = Counter(r["run"] for r in read_jsonl(results / "attempts.jsonl")
                    if r.get("config") == config)
    limit = 1 + args.retries
    lock, faulted = threading.Lock(), []

    def group(scenario, trial, chosen):
        with lock:
            numbers = {}
            for arm in chosen:
                attempts[run_label(scenario, arm, trial)] += 1
                tried[run_label(scenario, arm, trial)] += 1
                numbers[arm] = attempts[run_label(scenario, arm, trial)]
        outcome = execute_group(scenario, trial, numbers, options, tasks)
        for arm, (status, reason) in sorted(outcome.items()):
            label = run_label(scenario, arm, trial)
            print(f"{label} attempt {numbers[arm]}: {status}" + (f" ({reason})" if reason
                                                                 else ""), flush=True)
            if status == "fault" and tried[label] < limit:
                with lock:
                    faulted.append((scenario, trial, arm))

    def groups(wanted):
        out = {}
        for scenario, trial, arm in wanted:
            out.setdefault((trial, scenario), []).append(arm)
        return [(scenario, trial, chosen) for (trial, scenario), chosen in sorted(
            out.items(), key=lambda item: (item[0][0], scenarios.NAMES.index(item[0][1])))]

    labels = sorted({run_label(s, a, t) for t in args.trials for s in args.scenario
                     for a in args.arm})
    for label in labels:
        if label in complete:
            print(f"{label}: complete record with this configuration found, skipped",
                  flush=True)
        elif tried[label] >= limit:
            print(f"{label}: no complete record after {tried[label]} attempts, given up",
                  flush=True)
    wanted = [(s, t, a) for t in args.trials for s in args.scenario for a in args.arm
              if run_label(s, a, t) not in complete and tried[run_label(s, a, t)] < limit]
    while wanted:
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            list(pool.map(lambda g: group(*g), groups(wanted)))
        wanted, faulted[:] = list(faulted), []
        if wanted:
            print(f"trying {len(wanted)} faulted run(s) again, unmatched with their group",
                  flush=True)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("selfcheck", help="check the harness without a live session")
    run = sub.add_parser("run", help="run sessions and write their records")
    run.add_argument("--scenario", nargs="+", choices=scenarios.NAMES,
                     default=list(scenarios.NAMES))
    run.add_argument("--arm", nargs="+", choices=ARMS, default=list(ARMS))
    run.add_argument("--trials", type=trial_list,
                     help="such as 1-3 or 2 or 1,3 (default 1-3, or 1 with --pilot)")
    run.add_argument("--jobs", type=int, default=1,
                     help="scenario trials at once; each runs its arms at the same time")
    run.add_argument("--work", default=str(Path(tempfile.gettempdir()) / "tally-runs"),
                     help="where the run projects go (default: tally-runs in the system "
                          "temporary folder); its path names no arm")
    run.add_argument("--private", required=True,
                     help="where the transcripts go; never inside bench/")
    run.add_argument("--pilot", action="store_true",
                     help="write the records to results/pilot/, apart from scored records")
    run.add_argument("--results", help="another folder for the records, such as for a test")
    run.add_argument("--retries", type=int, default=2)
    run.add_argument("--budget", type=float, default=4.0, help="--max-budget-usd per session")
    run.add_argument("--max-turns", type=int, default=60)
    run.add_argument("--agent-command", default="claude",
                     help="the agent program; the self-check swaps in its stand-in")
    run.add_argument("--sessions", type=int, help="run only the first N sessions (tests)")
    run.add_argument("--stagger", type=float, help=argparse.SUPPRESS)
    report = sub.add_parser("report", help="print the Markdown tables")
    report.add_argument("--results", help="the folder of the records (default results/)")
    args = parser.parse_args(argv)
    try:
        if args.command == "run":
            return command_run(args)
        if args.command == "report":
            from harness import report
            print(report.render(Path(args.results).resolve() if args.results else RESULTS))
            return 0
        from harness import selfcheck
        return selfcheck.main()
    except HarnessError as error:
        print(f"run.py: {error}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("run.py: stopped; a run without a record is noted and tried again next time",
              file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
