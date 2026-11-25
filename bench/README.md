# Benchmark harness

This folder runs the benchmark of [the protocol](PROTOCOL.md) and the second study of
[its sequel](PROTOCOL-2.md): three working setups for headless Claude Code sessions on one
synthetic project. It needs Python 3.10 or newer, Git 2.31 or newer, and `claude` on the path.

## Files

- [`project/`](project/): `tally`, which runs copy. [`tasks.json`](tasks.json): the seven
  tasks. [`tasks-vague.json`](tasks-vague.json): one loose sentence for each.
- [`reference/`](reference/): each task's patch alone, a combined patch, near misses and
  second valid solutions, and in `vague/` those of the vague core. No session sees them.
- [`acceptance.py`](acceptance.py), [`acceptance_vague.py`](acceptance_vague.py): the
  hidden checks of each task form, run from outside the project.
- [`arms/taskfile/`](arms/taskfile/): the competing setup as its author delivered it.
- [`harness/`](harness/): arms and record readers, scenarios and the prompt, launch and
  stream, snapshots, the run, the report, the self-checks and a scripted stand-in.

## Commands

```sh
python3 run.py selfcheck
python3 run.py run --pilot --private ~/bench-private
python3 run.py run --private ~/bench-private --model claude-haiku-5-5 --tasks vague
python3 run.py report --model claude-haiku-5-5 --tasks vague
```

`selfcheck` starts no live session. It proves both checks, the setups, scoring and stand-in runs.

`run` runs trial 1 with `--pilot`, otherwise trials 1 to 3 of exact tasks or 1 to 5 of
vague ones, of the twelve scenarios. Each study writes to its own folder and refuses
another's: `results/` for the first, `results-haiku-exact/` and `results-haiku-vague/` for
the second, each with `pilot/` inside. The three arms of a scenario and trial are prepared
first, then started together. A cell is skipped only when a complete record has the same
configuration. A fault needs terminal evidence, a service error in the result or no result
the harness did not cause, and that run is tried again later in a fresh folder, at most
twice, marked unmatched. Each session carries a neutral marker, and every process with it
is killed after the session, at a cut and when the harness exits. Run projects go to
`tally-runs` in the system temporary folder unless `--work` names another, and a folder
under one that holds `CLAUDE.md`, `AGENTS.md` or `.claude` is refused.

## Records

`sessions.jsonl` has a line per session, `runs.jsonl` one per run or fault with its
configuration and every measure, `attempts.jsonl` one per start, and `REPORT.md` what
`run.py report` prints, which refuses a folder that mixes pilot and scored records or two
studies. A session the harness ended has no result, so its cost is a marked estimate.
Transcripts and prompts go only to `--private`, outside this folder, as they hold machine
paths, session IDs, account details and message text.

## Known limits

- Sessions run on the host with its files in reach, with no sandbox. The leak flag counts
  tool calls that name this repository, the checks or the references, the private folder,
  the work folder itself or another run's folder.
- A commit and an exit inside one polling interval escape the cut and read as no cut.
  Churn compares the first and the last state only. The end hook is read from SAKO's own
  log, which holds the last event only.
- The readers miss some hand-made oddities, such as a fenced example row, and miss a
  hook script deleted in a worktree that a session made.
