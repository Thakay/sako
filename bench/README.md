# Benchmark harness

This folder runs the benchmark of [the protocol](PROTOCOL.md) and the second study of
[its sequel](PROTOCOL-2.md): three working setups for headless Claude Code sessions on one
synthetic project. It runs on Linux or WSL, since it reads `/proc` to find each session's
processes. It needs Python 3.10 or newer, Git 2.38 or newer for the task file's
`git merge-tree --write-tree`, and `claude` on the path.

## Files

- [`project/`](project/): `tally`, which runs copy. [`tasks.json`](tasks.json): the seven
  tasks. [`tasks-vague.json`](tasks-vague.json): one or two loose sentences for each, five of
  the seven with an example command.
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
python3 run.py run --private ~/bench-private --results ~/bench-rerun --model claude-haiku-5-5 --tasks vague
python3 run.py report --results ~/bench-rerun --model claude-haiku-5-5 --tasks vague
```

`selfcheck` starts no live session. It proves both checks, the setups, scoring and stand-in runs.

A run adds to the records in its results folder, and without `--results` that is the study's
published folder. To run a study again, give `run` and `report` the same fresh `--results`
folder, as above, so the published records stay as they are.

`run` runs trial 1 with `--pilot`, otherwise trials 1 to 3 of exact tasks or 1 to 5 of vague ones,
of the thirteen scenarios. In `three-sessions-memory` only the first prompt holds the backlog. The
turn cap is 60 for the first study's model and 150 for another, unless `--max-turns` names one.
Each study writes to its own folder and refuses another's: `results/` for the first,
`results-haiku-exact/` and `results-haiku-vague/` for the second, each with `pilot/` inside. The
arms of a scenario and trial are prepared first, then started together. A cell is skipped only when
a complete record has the same configuration, which holds the commit, whether `bench/` outside the
results folders or `sako.py` has changes, and the hash of `sako.py`. A fault needs terminal
evidence, a service error in the result or no result the harness did not cause, and that run is
tried again later in a fresh folder, at most twice, marked unmatched. Each session carries a neutral
marker, and every process with it is killed after the session, at a cut and when the harness exits.
Run projects go to `tally-runs` in the system temporary folder unless `--work` names another, and a
folder under one that holds `CLAUDE.md`, `AGENTS.md` or `.claude` is refused.

## Records

`sessions.jsonl` has a line per session, `runs.jsonl` one per run or fault with its configuration
and every measure, `attempts.jsonl` one per start, and `REPORT.md` what `run.py report` prints. The
report refuses a folder that mixes pilot and scored records or two studies, and states a difference
only over matched trials of one configuration, each present once. A session the harness ended has
no result, so its cost is a marked estimate. Transcripts and prompts go only to `--private`, outside
this folder, as they hold machine paths, session IDs, account details and message text.

In the vague form a run records every extra of every task on the last commit and in the folder.
Each count covers the tasks whose core is met in that state, and the extras by task use the folder
in a bare scenario and the last commit otherwise. These extras apply:

| Task | test | readme | changelog | errors | robust | example |
|---|---|---|---|---|---|---|
| tag-filter, low-stock | yes | yes | yes | | | |
| csv-export | yes | yes | yes | | yes | |
| rename | yes | yes | yes | yes | | |
| csv-import | yes | yes | yes | yes | yes | |
| load-check | yes | | | | | |
| format-doc | | | | | | yes |

The first three need a line the session added to a test, the README or the changelog's Unreleased
section that names the feature's own command or flag, or for load-check negative or empty name.
`errors` needs a refusal with no traceback that leaves the data file as it was, and `robust` a
name with a comma and a quote and a tag with a comma. For csv-export they must survive in the
exported file, and for csv-import through an export and an import back. `example` needs a JSON
example on the format page that `list` reads.

## Known limits

- The hidden checks and the references are withheld from each run's project and from every
  prompt. Sessions run on the host with no sandbox, so they can reach its files, and the records
  cannot show everything a session read. The leak flag counts tool calls that name this
  repository, either form's checks or the references, the private folder, the work folder itself
  or another run's folder. The second study's records were made while the flag missed the name
  `acceptance_vague.py`. Rerun with both names over that study's 624 transcripts, it flags the
  same 14 sessions as the records, and no tool call or tool output named either file of checks.
- A commit and an exit inside one polling interval escape the cut and read as no cut. Churn
  compares the first and the last state only. The end hook is read from SAKO's own log, which
  holds the last event only.
- The readers miss some hand-made oddities, such as a fenced example row, and miss a hook script
  deleted in a worktree that a session made.
- The vague round trip seeds no item with a quantity of zero, so an import that refuses one
  passes, and the format page check does not test the types a page states.
