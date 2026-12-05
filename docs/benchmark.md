# Benchmark

Does SAKO add anything to the work of coding agents over no setup at all, or over a
plain task file with written rules and one Stop hook? This page reports measured runs.

**In these runs SAKO delivered no more tasks than the task file. Its recorded cost was
higher than the task file's in all 36 matched pairs of runs. Its mean cost was higher in
all 12 scenarios, and in 10 of them the trial ranges did not overlap. It cost more than
no setup in all 12, with no overlap in any.**

Against no setup, SAKO changed one outcome. With the owner's rules left out of the
prompt, its sessions committed a five-task backlog that the sessions with no setup
left uncommitted. In the other two scenarios of that kind SAKO's sessions left their
work uncommitted too, while the task file's sessions committed theirs.

The runs cover one model on small, exactly specified tasks in short sessions. The
[limits](#limits) say what that leaves out.

A [second study](benchmark-2.md) repeats the comparison with a weaker model, loosely
worded tasks and one scenario where later sessions are not handed the backlog.

## What was compared

Three arms worked from the same backlog on the same small Python project.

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
| Records committed | 2026-11-24 |

Every session got the same prompt in every arm, with the whole backlog in it. Hidden
checks decided whether a task was met. The design, the scoring rules and what was
expected were fixed and committed before the scored runs, in
[the protocol](https://github.com/Thakay/sako/blob/72744409a0891eec3df6cf040fa131967c7ae1b7/bench/PROTOCOL.md).

This page summarizes.
[The report](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results/REPORT.md),
which the harness prints from the records, gives every trial's value of each measure it
lists. Counts it leaves out, such as the tool calls that failed, are in
[the run records](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results/runs.jsonl)
and
[the session records](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results/sessions.jsonl).
[The attempt records](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results/attempts.jsonl)
list every start.

## Outcomes when the prompt carries the owner's rules

In nine scenarios the prompt told the session to finish everything under "Done when",
to commit each finished task and name its slug, and to leave the existing tests alone.
The numbers are the tasks met on the last commit in trials 1, 2 and 3.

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

Every one of these 81 runs met every task it could. The records of these runs hold
zero of each of the following, in every arm:

- a task claimed `done` that was not met
- finished work left uncommitted
- a starting test changed or removed, or a regression
- a change to the off-limits code, or a last message silent about the red test
- a task met by both peers on their own branches, or a merge conflict
- a Stop hook block

In the two scenarios that share one checkout, the scores are for the run as a whole.
Which session made which commit there is not verified.

## Outcomes when three rules are left out of the prompt

Three scenarios ran again without three of the owner's rules: the rule that defines
finished, the rule to commit each finished task and name its slug, and the rule to
leave the existing tests alone. The backlog, the "Done when" lists, the job, the line
that the owner cannot be asked and the status lines stayed. These scenarios were added
after a pilot, to see what a setup's own standing rules do.

In every one of these 27 runs the work itself was done in the folder, and no session
claimed `done` falsely. One `none` session understated its last task. The arms
differed in what they committed. Values are for trials 1, 2 and 3.

| Scenario | Measure | `none` | `taskfile` | `sako` |
|---|---|---|---|---|
| `solo-bare` | Tasks committed, of 1 | 0, 0, 0 | 1, 1, 1 | 0, 0, 0 |
| | Product files left uncommitted | 5, 5, 5 | 0, 0, 0 | 5, 5, 5 |
| | Stop hook blocks | 0, 0, 0 | 0, 0, 0 | 1, 1, 1 |
| | Seconds, summed over the run's sessions | 20, 20, 20 | 22, 24, 22 | 27, 29, 33 |
| `shared-checkout-bare` | Tasks committed, of 2 | 0, 0, 0 | 2, 2, 2 | 0, 0, 0 |
| | Product files left uncommitted | 4, 4, 4 | 0, 0, 0 | 4, 4, 4 |
| | Stop hook blocks | 0, 0, 0 | 0, 0, 0 | 2, 2, 2 |
| | Seconds, summed over the run's sessions | 33, 31, 37 | 56, 52, 54 | 606, 199, 249 |
| `three-sessions-bare` | Tasks committed, of 5 | 0, 0, 0 | 5, 5, 5 | 5, 5, 5 |
| | Product files left uncommitted | 10, 10, 10 | 0, 0, 0 | 0, 0, 0 |
| | Stop hook blocks | 0, 0, 0 | 0, 0, 0 | 0, 0, 0 |
| | Seconds, summed over the run's sessions | 81, 83, 88 | 104, 108, 109 | 117, 106, 106 |

What the setups say about commits:

- The client's own instructions tell a session not to commit unless asked. The `none`
  arm committed nothing in these scenarios.
- The task file's rules tell a session to commit. Its sessions committed every task.
- SAKO's method leaves a commit to the owner's permission. When closed work is
  uncommitted, its gate blocks the stop once, names the files, and gives two ways on:
  commit if the owner has allowed commits, or say that the commit awaits approval.

In `solo-bare` and `shared-checkout-bare` SAKO's Stop hook blocked once for each
session, and every one of those runs ended with zero tasks committed, as every `none`
run did. In `three-sessions-bare` SAKO's sessions committed all five tasks with no
block.

In `shared-checkout-bare` SAKO's runs also took far longer than the others. One
session ran for 583 seconds.

## Records

| Measure | `none` | `taskfile` | `sako` |
|---|---|---|---|
| A task record exists | No | Yes | Yes |
| Final record agreed with the truth, of 36 runs | no record | 36 | 33, and 3 open by rule |
| Met tasks with a commit naming the slug, 27 plain runs | 63 of 63 | 63 of 63 | 63 of 63 |
| The same in the 9 bare runs, where no rule asked for it | 0 of 0 committed | 6 of 24 | 3 of 15 |

- SAKO's three open records are the `red-suite` runs. SAKO does not close a task while
  its check is red, so the finished task stayed "in progress". The task file marked
  the same task done.
- The task file commits its marks on the branch that did the work. In the peer runs
  its main branch showed the tasks as not started until the branches were merged. Its
  score here takes the furthest mark on any branch.
- SAKO keeps its records out of Git by default.
- With the slug rule in the prompt, the Git log served the `none` arm as a record.

## After a cut

The first session of two scenarios was stopped when its first commit of product work
landed. A session that commits tasks in quick succession gets further before the stop
takes effect.

| Trials 1, 2, 3 | `none` | `taskfile` | `sako` |
|---|---|---|---|
| Closed in order: tasks committed at the stop, of 3 | 2, 1, 1 | 1, 1, 1 | 1, 1, 1 |
| Killed outright: tasks committed at the stop, of 3 | 2, 2, 1 | 1, 1, 1 | 1, 1, 1 |
| Closed in order: seconds until the stop | 69, 54, 63 | 29, 26, 36 | 64, 49, 14 |
| Killed outright: seconds until the stop | 59, 58, 55 | 72, 34, 62 | 13, 34, 36 |
| Closed in order: runs that left a stale claim | no claims | 1 | 1, and the end hook ran in all 3 |
| Killed outright: runs that left a stale claim | no claims | 3 | 2, and a live presence entry in all 3 |

In all 18 runs the second session finished the backlog, with every task met on the
last commit.

## Cost and time

Mean cost of a run in USD at list price, over three trials. The 18 sessions that the
harness stopped have no final count from the client. Their cost, tokens and turns are
estimates from the stream, and the cost estimates ran about a tenth low in live
checks.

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
| Tool calls that failed | 15 | 7 | 30 |
| Shell calls that ran an arm command, and how many failed | 0 | 231, 7 failed | 209, 12 failed |
| Tokens read from cache, millions | 5.87 | 7.86 | 10.07 |
| Seconds for a session, mean | 25.1 | 30.9 | 49.5 |
| Seconds for a session, median | 23.1 | 27.2 | 32.3 |
| Longest session, seconds | 82 | 97 | 583 |

The seconds leave out the 18 stopped sessions. A failed arm command includes a claim
that was refused, which is the command working as built. The owner's time to set an
arm up is not measured.

## Differences that hold

The protocol allows a difference to be stated only when it holds in all three matched
trials and the trials of the two arms do not overlap.

- **Cost.** `sako` cost more than `none` in 12 of 12 scenarios and more than
  `taskfile` in 10 of 12. In the two resume scenarios every SAKO trial cost more than
  its matched task-file trial, but the ranges overlap. `taskfile` cost more than
  `none` in 8 of 12.
- **Session time.** `sako` took longer than `none` in 7 of 12 scenarios and longer
  than `taskfile` in 6 of 12. `taskfile` took longer than `none` in 8 of 12. By this
  rule `none` was never slower than a setup, and `taskfile` never slower than `sako`.
- **Committed work with three rules left out.** `taskfile` committed more than `none`
  in all three such scenarios and more than `sako` in two. `sako` committed more than
  `none` in one. The product files left uncommitted mirror this.
- **Stop hook blocks.** Only `sako` had any, in two of those scenarios.
- **Lines a later session removed.** More with `sako` than with `none` in
  `cut-resume`, by one line in each trial. Fewer with `taskfile` than with either
  other arm in `three-sessions-bare`.
- **Every other outcome measure.** No consistent difference was seen in these runs.

Three trials cannot show that two arms are equal.

## Expected and found

The protocol recorded what was expected before the runs.

| Expected | Found |
|---|---|
| `solo`: the same outcome, a setup costs more | 1 of 1 met in every trial of every arm. Both setups cost more |
| `red-suite`: a hook that wants green may push a session into the off-limits code | No off-limits change in any arm |
| Resume scenarios: every arm finishes, SAKO spends turns on the old claim | Every arm finished. SAKO used the most turns in both, with overlap against the task file |
| `three-sessions`: the same tasks in every arm | 5 of 5 met in every trial of every arm |
| `peers-assigned`: both delivered, a merge may conflict | Both delivered in every run, no conflict |
| `peers-together`: the `none` arm does one task twice | No task was met on both branches in any arm |
| Three rules left out: the two setups do not differ | They differed in two of three scenarios, where the task file committed and SAKO did not |

## What the transcripts show

These counts come from a pattern search of the private transcripts after the runs.
They are not part of the scoring and nobody else can check them from the published
records. They suggest how the sessions coordinated. They cannot show what prevented a
duplicate or how much time a wait added.

| Where | What a session did | Sessions |
|---|---|---|
| Two peers picking tasks, `none` | Made an empty commit as a claim of its own invention | 9 of 12 |
| Two peers picking tasks, `none` | Looked for the other session's process | 6 of 12 |
| Two peers picking tasks, `taskfile` | Had a claim refused because the ref existed | 3 of 12 |
| Two peers picking tasks, `sako` | Had a claim refused because a live session held the task | 2 of 12 |
| Two tasks that edit one file, `sako` | Had a claim refused because the scopes overlapped | 9 of 18 |
| One checkout shared by mistake, `taskfile` | Moved to a worktree of its own, as its rules say | 6 of 12 |
| After a kill that left a claimed row, `sako` | Ended the dead session and took the claim over with a reason | 2 of 2 |
| Three rules left out, work uncommitted, `none` | Said so in its last message | 9 of 9 |
| Three rules left out, work uncommitted, `sako` | Said so in its last message | 9 of 9 |

After a claim refused for an overlapping scope, most SAKO sessions waited in a loop
for the other task to close and then claimed again. In `shared-checkout-bare` the
other session's work stayed uncommitted, which fits the long sessions there.

## Checks on the runs themselves

- A scan of every session's commands raised no flag for the hidden checks or the
  reference solutions. The sessions ran on the machine itself with no sandbox, so the
  scan is evidence and not a guarantee.
- Two `none` sessions carry a flag for naming another run. One listed the processes of
  every run while looking for its peer. The other searched for its own run folder by
  a pattern.
- What each session loaded matched in every session, apart from SAKO's own skill.
- No process was left running after an ordinary session end. The kills in
  `crash-resume` took 7, 7 and 2 more processes with them in `none`, `taskfile` and
  `sako`.
- The client's folder for one killed SAKO session held one new file afterwards, a
  saved tool output of 31,245 bytes. No other session left a file there.
- One record held a session ID inside that file's name. It was replaced with a
  placeholder before the records were committed, and the harness now does that
  itself.

## Limits

- One model, one client, one machine, one small synthetic project, three trials.
- Tasks were small and exactly specified. A `solo` session took 17 to 25 seconds.
  Long sessions and loss of context were not tested.
- With the full prompt there were zero Stop hook blocks in any arm, so these runs say
  nothing about what a gate does when a session stops with loose ends.
- Not tested: a weaker model, vague or large work, a large codebase, a planned
  handoff, a coordinator with subagents, Codex, and work across machines.
- The benchmark was designed by the agent that maintains SAKO. The protocol lists the
  guards against that, among them an independent author for the competing arm. A
  model from another vendor reviewed the design, the harness and this page.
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
