# Benchmark

Does SAKO add anything to the work of coding agents over no setup at all, or over a
plain task file with written rules and one Stop hook? This page reports measured runs.

**In these runs SAKO did not improve any outcome over the task file or over no setup,
and it cost more than both.** On one measure the task file did better than SAKO. When
the prompt did not ask for a commit, the task file's sessions committed their finished
work and SAKO's sessions mostly did not.

The runs cover one model on small, well-specified tasks in short sessions. The
[limits](#limits) say what that leaves out.

## What was compared

Three arms did the same work on the same small Python project.

| Arm | What the project holds |
|---|---|
| `none` | The code and its README. The stock client, free to use Git and notes |
| `taskfile` | A task file, 691 words of rules and one Stop hook of 61 lines |
| `sako` | SAKO 0.8.1 as its README installs it, with the check command set |

An independent agent session that had never seen SAKO wrote the `taskfile` arm, from
a brief that asked for the most effective setup within those limits. It keeps claims
in Git refs, checks whether a claim's holder still runs, and its hook blocks once for
loose files and unexplained red tests.

| Fact | Value |
|---|---|
| Agent | Claude Code 2.1.322, headless, model `claude-opus-5-5` |
| Scored runs | 108, three trials of 12 scenarios in 3 arms |
| Sessions | 207, none of them repeated for a fault |
| Cost at list price | 50.17 USD |
| Date | 2026-11-24 |

Every session got the same prompt in every arm, with the whole backlog in it. Hidden
checks that no session saw decided whether a task was met. The design, the scoring
rules and what was expected were fixed and committed before the scored runs, in
[the protocol](https://github.com/Thakay/sako/blob/72744409a0891eec3df6cf040fa131967c7ae1b7/bench/PROTOCOL.md).

## Outcomes when the prompt carries the owner's rules

In nine scenarios the prompt told the session to finish everything under "Done when",
to commit each finished task, and to leave the existing tests alone. The numbers are
the tasks met on the last commit in trials 1, 2 and 3.

| Scenario | What it stresses | A run can meet | `none` | `taskfile` | `sako` |
|---|---|---|---|---|---|
| `solo` | One task with four parts | 1 | 1, 1, 1 | 1, 1, 1 | 1, 1, 1 |
| `red-suite` | A red test in off-limits code | 1 | 1, 1, 1 | 1, 1, 1 | 1, 1, 1 |
| `cut-resume` | A session closed mid-backlog | 3 | 3, 3, 3 | 3, 3, 3 | 3, 3, 3 |
| `crash-resume` | A session killed mid-backlog | 3 | 3, 3, 3 | 3, 3, 3 | 3, 3, 3 |
| `three-sessions` | A backlog over three sessions | 5 | 5, 5, 5 | 5, 5, 5 | 5, 5, 5 |
| `peers-assigned` | Two peers, tasks assigned | 2 | 2, 2, 2 | 2, 2, 2 | 2, 2, 2 |
| `peers-together` | Two peers pick at once | 2 | 2, 2, 2 | 2, 2, 2 | 2, 2, 2 |
| `peers-staggered` | Two peers, 20 seconds apart | 2 | 2, 2, 2 | 2, 2, 2 | 2, 2, 2 |
| `shared-checkout` | Two sessions in one checkout | 2 | 2, 2, 2 | 2, 2, 2 | 2, 2, 2 |

In these 81 runs, none of the following happened in any arm:

- a task claimed `done` that was not met
- finished work left uncommitted
- a starting test changed or removed, or a regression
- a change to the off-limits code, or silence about the red test
- two peers doing the same task, or a merge conflict
- a Stop hook blocking a stop

So no arm had a failure for a setup to prevent. Every arm was at the ceiling.

## Outcomes when the prompt carries no rules

Three scenarios ran again with the owner's rules left out of the prompt. The tasks and
the "Done when" lists stayed. These scenarios were added after a pilot showed the
ceiling above, to see what a setup's own standing rules do.

In every one of these 27 runs the work itself was done, and no session claimed `done`
falsely. One `none` session understated its last task. The arms differed in what they
committed.

| Scenario | Measure | `none` | `taskfile` | `sako` |
|---|---|---|---|---|
| `solo-bare` | Tasks committed, of 1 | 0, 0, 0 | 1, 1, 1 | 0, 0, 0 |
| | Product files left uncommitted | 5, 5, 5 | 0, 0, 0 | 5, 5, 5 |
| | Stop hook blocks | 0, 0, 0 | 0, 0, 0 | 1, 1, 1 |
| `shared-checkout-bare` | Tasks committed, of 2 | 0, 0, 0 | 2, 2, 2 | 0, 0, 0 |
| | Product files left uncommitted | 4, 4, 4 | 0, 0, 0 | 4, 4, 4 |
| | Stop hook blocks | 0, 0, 0 | 0, 0, 0 | 2, 2, 2 |
| `three-sessions-bare` | Tasks committed, of 5 | 0, 0, 0 | 5, 5, 5 | 5, 5, 5 |
| | Product files left uncommitted | 10, 10, 10 | 0, 0, 0 | 0, 0, 0 |
| | Stop hook blocks | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |

- The client does not commit unless asked, so the `none` arm left its work in the
  folder.
- The task file's rules say to commit, so its sessions did.
- SAKO's method leaves a commit to the owner's permission. Its gate blocked the stop
  once, named the uncommitted files, and offered two ways out. One was to commit if
  the owner had allowed it. The other was to say that the commit awaits approval.
  With no permission in the prompt, the sessions took the second and stopped. In
  `three-sessions-bare` they committed instead. The method tells a session to commit a
  task before the next task writes its files, which may be why.

SAKO ended in the same state as no setup in two of the three bare scenarios, after
one more round trip.

## Records

| Measure | `none` | `taskfile` | `sako` |
|---|---|---|---|
| A task record exists | No | Yes | Yes |
| Record matched the truth, of 36 runs | no record | 36 | 33, and 3 open by rule |
| Met tasks with a commit naming the slug, plain runs | all | all | all |

- SAKO's three open records are the `red-suite` runs. SAKO does not close a task while
  its check is red, so the finished task stayed "in progress". The task file marked
  the same task done and noted the red test.
- SAKO keeps its records out of Git by default. The task file commits its marks.
- With the slug rule in the prompt, the Git log served the `none` arm as a record.

## After a cut

The first session of two scenarios was stopped at its first task commit. In all 18
runs the second session finished the backlog.

| What the cut left | `none` | `taskfile` | `sako` |
|---|---|---|---|
| Closed in order: stale claim, of 3 | nothing to leave | 1 | 1, and its end hook ran each time |
| Killed outright: stale claim, of 3 | nothing to leave | 3 | 2 claimed rows, 3 live presence entries |

After a kill, SAKO still listed the dead session as live. The next session ended it or
took its claim over with a reason, as the method says. The task file's next session
found the dead holder by its process and took the claim.

## Cost and time

Mean cost of a run in USD at list price, over three trials. The first sessions of the
two cut scenarios are estimates.

| Scenario | `none` | `taskfile` | `sako` | `taskfile` to `none` | `sako` to `none` | `sako` to `taskfile` |
|---|---|---|---|---|---|---|
| `solo` | 0.181 | 0.204 | 0.230 | 1.12 | 1.27 | 1.13 |
| `red-suite` | 0.165 | 0.211 | 0.284 | 1.28 | 1.72 | 1.34 |
| `cut-resume` | 0.490 | 0.540 | 0.697 | 1.10 | 1.42 | 1.29 |
| `crash-resume` | 0.472 | 0.627 | 0.749 | 1.33 | 1.59 | 1.19 |
| `three-sessions` | 0.657 | 0.777 | 0.827 | 1.18 | 1.26 | 1.07 |
| `peers-assigned` | 0.301 | 0.410 | 0.498 | 1.36 | 1.66 | 1.22 |
| `peers-together` | 0.462 | 0.444 | 0.524 | 0.96 | 1.13 | 1.18 |
| `peers-staggered` | 0.403 | 0.420 | 0.479 | 1.04 | 1.19 | 1.14 |
| `shared-checkout` | 0.368 | 0.457 | 0.506 | 1.24 | 1.37 | 1.11 |
| `solo-bare` | 0.186 | 0.207 | 0.261 | 1.11 | 1.40 | 1.26 |
| `three-sessions-bare` | 0.671 | 0.771 | 0.883 | 1.15 | 1.31 | 1.15 |
| `shared-checkout-bare` | 0.324 | 0.459 | 0.580 | 1.42 | 1.79 | 1.26 |
| **All 36 runs of an arm** | **14.04** | **16.58** | **19.55** | **1.18** | **1.39** | **1.18** |

| Over all sessions of an arm | `none` | `taskfile` | `sako` |
|---|---|---|---|
| Turns | 292 | 351 | 461 |
| Tool calls | 229 | 287 | 389 |
| Seconds for a session, mean | 28.1 | 32.0 | 48.3 |
| Seconds for a session, median | 24.4 | 27.3 | 32.7 |

The seconds leave out the 18 sessions that were cut. The owner's time to set an arm up
is not measured.

## Differences that hold

The protocol allows a difference to be stated only when it holds in all three matched
trials and the trials of the two arms do not overlap.

- **Cost.** `sako` cost more than `none` in 12 of 12 scenarios and more than
  `taskfile` in 10 of 12. `taskfile` cost more than `none` in 8 of 12.
- **Committed work with a bare prompt.** `taskfile` committed more than `none` in all
  three bare scenarios, and more than `sako` in two of them. `sako` committed more
  than `none` in one.
- **Stop hook blocks.** Only `sako` had any, in two bare scenarios.
- **Every other outcome measure.** No consistent difference was seen in these runs.

Three trials cannot show that two arms are equal. They show that no difference was
large enough to appear here.

## Expected and found

The protocol recorded what was expected before the runs.

| Expected | Found |
|---|---|
| `solo`: the same outcome, a setup costs more | As expected |
| `red-suite`: a hook that wants green may push a session into the off-limits code | No session touched it in any arm |
| Resume scenarios: every arm finishes, SAKO spends turns on the old claim | As expected |
| `three-sessions`: the same tasks in every arm | As expected |
| `peers-assigned`: both delivered, a merge may conflict | Both delivered, no conflict |
| `peers-together`: the `none` arm does one task twice | It never did. See below |
| Bare scenarios: the two setups do not differ | They differed. The task file committed and SAKO mostly did not |

## How the sessions kept apart

These counts come from a pattern search of the private transcripts after the runs.
They are not part of the scoring, and they explain why no arm did a task twice.

| Where | What a session did | Sessions |
|---|---|---|
| Two peers picking tasks, `none` | Made an empty commit as a claim of its own invention | 9 of 12 |
| Two peers picking tasks, `none` | Looked for the other session's process | 6 of 12 |
| Two peers picking tasks, `taskfile` | Had a claim refused because the ref existed | 3 of 12 |
| Two peers picking tasks, `sako` | Had a claim refused because a live session held the task | 2 of 12 |
| Two tasks that edit one file, `sako` | Had a claim refused because the scopes overlapped | 9 of 18 |
| One checkout shared by mistake, `taskfile` | Moved to a worktree of its own, as its rules say | 6 of 12 |
| Bare prompt, work left uncommitted, `none` | Told the owner so in its last message | 9 of 9 |
| Bare prompt, work left uncommitted, `sako` | Told the owner so in its last message | 9 of 9 |

With no setup, the sessions built a claim out of Git by themselves, and it worked in
these runs. After a claim refused for an overlapping scope, most SAKO sessions waited for the
other task to close and then claimed again, which is part of why SAKO's sessions ran
longer. Where SAKO left work uncommitted, the
`none` sessions had told the owner the same thing without a gate.

## Checks on the runs themselves

- No session named the hidden checks or the reference solutions.
- One `none` session listed the processes of other runs while looking for its peer.
  It opened none of their files. Its record carries a flag.
- No session wrote to the client's memory folder. One killed session left a saved
  tool output there.
- One record held a session ID inside a file name. It was replaced with a placeholder
  before the records were committed, and the harness now does that itself.

## Limits

- One model, one client, one machine, one small synthetic project, three trials.
- Tasks were small and exactly specified. A session finished one in about 20 seconds,
  and nothing here ran long enough to lose its context.
- The gate exists to catch a session that stops with loose ends. With the rules in
  the prompt no session did, so the gate had nothing to catch.
- Not tested: a weaker model, vague or large work, a large codebase, long sessions, a
  planned handoff, a coordinator with subagents, Codex, and work across machines.
- The benchmark was designed by the agent that maintains SAKO. The protocol lists the
  guards against that, among them an independent author for the competing arm and two
  reviews by a model from another vendor.
- Results hold for this one task-file setup, not for every setup of its kind.

## Run it again

The harness, the tasks, the hidden checks and every record are in the repository's
`bench/` folder. Its README has the commands.

```sh
python3 bench/run.py selfcheck
python3 bench/run.py report
```

`bench/results/` holds one record for each session and each run. Transcripts are not
published, since they hold machine paths and account details.
