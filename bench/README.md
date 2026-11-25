# Benchmark harness

This folder runs the benchmark that [the protocol](PROTOCOL.md) fixes: three working
setups for headless Claude Code sessions on one small synthetic project. It needs
standard-library Python 3.10 or newer, Git 2.31 or newer, and `claude` on the path.

## Files

- [`PROTOCOL.md`](PROTOCOL.md): the design. [`project/`](project/): `tally`, which runs copy.
- [`tasks.json`](tasks.json): the seven tasks and the files each reference touches.
- [`reference/`](reference/): each task's patch alone, a combined patch, near misses in
  `near-miss/` and second valid solutions in `alternative/`. No session sees them.
- [`acceptance.py`](acceptance.py): the hidden checks, run from outside the project.
- [`arms/taskfile/`](arms/taskfile/): the competing setup as its author delivered it.
- [`harness/`](harness/): arms and record readers, scenarios and the prompt, launch and
  stream, snapshots, the run, the report, the self-check and a scripted stand-in.
- [`run.py`](run.py): the commands below. `results/` holds what they write.

## Commands

```sh
python3 run.py selfcheck
python3 run.py run --pilot --private ~/bench-private
python3 run.py run --private ~/bench-private --jobs 2
python3 run.py report > report.md
```

`selfcheck` starts no live session. It proves the tasks, checks, patches, setups, readers
and scoring rules, and drives scenarios in every arm to scored records with the stand-in.

`run` runs trial 1 with `--pilot` into `results/pilot/`, otherwise trials 1 to 3, of the
twelve scenarios, three of them bare twins without the owner's three rules. It prepares
the three arms of a scenario and trial, then starts their sessions together, and skips a
cell only when a complete record has the same configuration. A fault needs terminal
evidence, a service error in the result or no result the harness did not cause. Such a
run is tried again later in a fresh folder, at most twice, and marked unmatched. Each
session carries a neutral marker, and every process with it is killed after the session,
at a cut and when the harness exits. Run projects go to `tally-runs` in the system
temporary folder unless `--work` names another, in randomly named folders. A folder under
one that holds `CLAUDE.md`, `AGENTS.md` or `.claude` is refused.

## Records

`sessions.jsonl` has a line per session, `runs.jsonl` one per run or fault with its
configuration and every measure, and `attempts.jsonl` one per start. `REPORT.md` is what
`run.py report` prints from the scored records. The report refuses a
folder that mixes pilot and scored records. A session the harness ended has no result, so
its cost is a marked estimate, about a tenth low in the live checks. Transcripts and
prompts go only to `--private`, outside this folder, as they hold machine paths, session
IDs, account details and message text.

## Known limits

- Sessions run on the host with its files in reach, with no sandbox. The leak flag counts
  tool calls that name this repository, the checks or the references, the private folder,
  the work folder itself or another run's folder.
- A commit and an exit inside one polling interval escape the cut and read as no cut.
- The readers miss some hand-made oddities, such as a fenced example row, and miss a
  hook script deleted in a worktree that a session made.
- Churn compares the first and the last state only. The end hook is read from SAKO's
  own log, which holds the last event only.
