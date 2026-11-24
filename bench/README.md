# Benchmark harness

This folder runs the benchmark that [the protocol](PROTOCOL.md) fixes: three working
setups for headless Claude Code sessions on one small synthetic project. It needs
standard-library Python 3.10 or newer, Git 2.31 or newer, and `claude` on the path.

## Files

- [`PROTOCOL.md`](PROTOCOL.md): the design, fixed before the runs.
- [`project/`](project/): `tally`, the starting project that every run copies.
- [`tasks.json`](tasks.json): the seven tasks and the files each reference touches.
- [`reference/`](reference/): each task's patch alone, a combined patch, a near miss per
  task in `near-miss/`, and in `alternative/` a second valid solution where a task leaves
  a choice. No session sees them.
- [`acceptance.py`](acceptance.py): the hidden checks, run from outside the project.
- [`arms/taskfile/`](arms/taskfile/): the competing setup as its author delivered it.
- [`harness/`](harness/): the arms and record readers, scenarios and the prompt, launch
  and stream, snapshots, the run, the report, the self-check and a scripted stand-in.
- [`run.py`](run.py): the commands below. `results/` holds what they write.

## Commands

```sh
python3 run.py selfcheck
python3 run.py run --pilot --private ~/bench-private
python3 run.py run --private ~/bench-private --jobs 2
python3 run.py report > report.md
```

`selfcheck` starts no live session. It proves each task unmet at the start and met by
its patch alone, near misses unmet, alternatives met, regressions passing at every step,
a clean setup of every arm for every scenario, and one scenario per arm driven to a
scored record by the stand-in.

`run` runs trial 1 with `--pilot` and writes to `results/pilot/`, otherwise trials 1 to
3; `--scenario`, `--arm` and `--trials` narrow it. The three arms of a scenario and trial
run at the same time. A run with a complete record is skipped, so a stopped run starts
again cleanly. A service error, a rate limit or a harness crash is logged and that run is
tried again later in a fresh folder, at most twice. The first session of `cut-resume` and
`crash-resume` is cut at its first commit that changes a product file, found by polling
Git, with SIGTERM to the client or SIGKILL to its process group. Run projects go to
`tally-runs` in the system temporary folder unless `--work` names another, each in a
randomly named folder, since a session sees its path. A folder under one that holds
`CLAUDE.md`, `AGENTS.md` or `.claude` is refused, since the client would load that file.

## Records

`sessions.jsonl` has a line per session: what it loaded, how it ended, turns, tokens,
cost, hooks, arm commands, commits, its claims against its own snapshot, and the arm's
record then. `runs.jsonl` has a line per run or fault with every measure of the protocol,
and `attempts.jsonl` logs each start, so a run cut short by a stop shows as a fault. A
session the harness ended has no result event, so its cost is a marked estimate, about a
tenth below the client's figure in the live checks. The stream ends before the SessionEnd
hook runs, so for `sako` the records read that hook from SAKO's own hook log.

## Not published

Transcripts and prompts go only to the `--private` folder, which must lie outside this
folder, since they hold machine paths, session IDs, account details and message text.
The records carry run labels instead. The run folders stay in the work folder.
