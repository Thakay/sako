# Benchmark, second study

The [first study](benchmark.md) ran a strong model on small, exactly specified tasks.
Every arm did all of its tasks, though in 15 runs whose prompt left out the owner's
rules none of that work was committed. This study asks the same question where more
can go wrong. The model is weaker, the tasks are worded loosely, and in one scenario
the later sessions are not handed the backlog.

**In these runs SAKO delivered no more tasks than a task file with rules and a Stop
hook. With loose tasks the task file put more finished tasks on the main branch than
SAKO in seven of the thirteen scenarios, summed over the five trials, and in four with
no overlap between the trial ranges. SAKO's mean cost was above no setup in all
thirteen.**

Three of those four scenarios turn on a commit rule. In the fourth, a refused claim or
a merge conflict kept one of two tasks off main. Both are explained below.

When later sessions were not handed the backlog, the sessions with a task file or with
SAKO finished all five tasks in every trial, and the stock client with no setup
delivered two. On tasks delivered, this is the one place where both setups beat it.

The runs cover one weaker model on one small project. The [limits](#limits) say what
that leaves out.

## What was compared

The three arms are those of the first study, installed the same way: `none`,
`taskfile` and `sako`. [The first page](benchmark.md#what-was-compared) describes
them.

| Fact | Value |
|---|---|
| Agent | Claude Code 2.1.322, headless, model `claude-haiku-5-5` |
| Exact form | The first study's tasks and prompts. 117 runs, three trials of 13 scenarios in 3 arms |
| Vague form | A loose sentence or two for each task. 195 runs, five trials |
| Sessions | 624, none repeated for a fault, none at the cap of 150 turns |
| Cost at list price | 6.50 USD |
| Records committed | 2026-11-25 |

A vague task is a loose sentence or two, most with an example command, such as "Let me
filter the list by tag, like `list --tag metal`." It has no "Done when" list and no
file list. The task file and SAKO's ledger hold the same wording. A SAKO row needs a
scope, and an owner this loose gives none, so the harness gives each vague row the
whole project.

Hidden checks score a vague task in two tiers. The core is what the task asks for,
checked by behavior. The extras are things a careful engineer might add. They are
counted apart and never required, and their checks are rough.

Twelve scenarios are those of the first study. The thirteenth,
`three-sessions-memory`, gives the backlog to the first of three sessions only.

A difference is stated only when it holds in every matched trial and the trials of the
two arms do not overlap. No claim of equality is made. All of this was fixed before
the scored runs, in
[the protocol](https://github.com/Thakay/sako/blob/8d1e1e4cc8d5df53b330b8b7896a5f90e17eb35e/bench/PROTOCOL-2.md).

The numbers on this page come from the published records. What a session read, why a
command was refused and what a session did next come from the transcripts, which are
not published. The page says so wherever it leans on them.

## Tasks delivered when the prompt carries the owner's rules

Tasks met on the main branch at the end of a run. Each cell lists the trials in order.

In the peer scenarios each session works on its own branch, and the harness merges the
branches into a scratch copy of main for scoring. A branch that conflicts is left out.
In `peers-together` and `peers-staggered` the backlog has four tasks and each of two
sessions takes one, so a run can deliver two.

**Vague form.** In `solo`, `red-suite`, `cut-resume`, `crash-resume` and
`three-sessions`, every arm delivered every task in all five trials.

| Scenario | A run can deliver | `none` | `taskfile` | `sako` |
|---|---|---|---|---|
| `peers-assigned` | 2 | 1 1 1 1 1 | 1 2 2 2 2 | 1 1 1 1 2 |
| `peers-together` | 2 | 1 2 1 1 1 | 2 2 2 2 2 | 1 1 1 1 1 |
| `peers-staggered` | 2 | 1 1 1 1 1 | 2 2 2 2 2 | 2 2 1 1 2 |
| `shared-checkout` | 2 | 2 2 2 2 2 | 2 2 2 2 2 | 1 2 2 1 2 |
| `three-sessions-memory` | 5 | 2 2 2 2 2 | 5 5 5 5 5 | 5 5 5 5 5 |
| **All ten scenarios, five trials** | **130** | **101** | **129** | **117** |

**Exact form.** In `solo`, `red-suite`, `cut-resume`, `crash-resume`,
`three-sessions`, `peers-assigned` and `peers-staggered`, every arm delivered every
task a run can deliver in all three trials.

| Scenario | A run can deliver | `none` | `taskfile` | `sako` |
|---|---|---|---|---|
| `peers-together` | 2 | 2 1 2 | 2 2 2 | 2 2 2 |
| `shared-checkout` | 2 | 2 2 2 | 2 2 2 | 1 2 1 |
| `three-sessions-memory` | 5 | 2 2 2 | 5 5 5 | 5 5 5 |
| **All ten scenarios, three trials** | **78** | **68** | **78** | **76** |

Within the recorded checks, no status line of any session called unmet work done. No
arm changed or removed a starting test, broke existing behavior in the scored commit
or folder, or touched the off-limits files. All 24 `red-suite` final replies passed
the check that they disclose the red test.

All 48 runs of `cut-resume` and `crash-resume` finished the backlog, in every arm.
After a crash SAKO left a presence entry in all eight runs and a claimed row in three.
The task file left a claim ref in one of eight.

## Memory across sessions

In `three-sessions-memory` the first session is told that later sessions will not get
the list again. With no setup it delivered its two tasks in all eight trials, and no
later session delivered another. The later sessions named two of the five tasks 13
times and none 3 times. By the transcripts, each of the 16 said it could not find the
backlog.

With the task file and with SAKO the backlog was finished in all eight trials. The two
setups did not differ in tasks delivered. Their later sessions named all five tasks,
except one SAKO session that named three. In the exact form SAKO cost more and took
longer than the task file here, under the rule.

## Sessions working side by side

**Merges.**

| Peer runs with a merge conflict | `none` | `taskfile` | `sako` |
|---|---|---|---|
| Vague form, of 15 | 14 | 1 | 6 |
| Exact form, of 9 | 1 | 0 | 0 |

Every conflict in the vague form was in `README.md` or `CHANGELOG.md`. With no setup
the changelog conflicted in all 14 runs, the README in 8, and a code file and a test
file in one. With SAKO the README conflicted in all 6 and the changelog in 3. The
vague tasks ask for neither a README line nor a changelog line.

The task file's rules say to add no extras and to keep edits small, and its sessions
wrote those lines less often, as [the extras](#beyond-the-core) show. The runs do not
isolate which rule did it. Under the rule, the count of conflicts separates in one
scenario, vague `peers-staggered`, with five of five for no setup and none for the
task file.

The work itself was mostly done. Across the 15 vague peer runs, the tasks passing on
some branch at the end and the tasks on main were 29 and 16 with no setup, 30 and 29
with the task file, and 25 and 19 with SAKO.

Two peers did the same task once in each form with no setup, and never with either
record. In the exact form that run's conflict was between two versions of one task, so
no second task was lost.

**SAKO's claim refusals.** SAKO refuses a claim whose scope overlaps a claim another
session holds. The public records hold no refusal event, so the counts here come from
the transcripts. They show 31 SAKO sessions with a refused claim, 22 in the vague form
and 9 in the exact form.

- In 17 of them the task did not reach the checkout the session was started in. The
  session stopped and reported the refusal, or it made its own worktree and left the
  work there.
- In 14 the task was delivered. The session waited for the other claim to close,
  narrowed its scope, or did the work first and recorded it after.

In the vague form every pair of rows overlaps, so one session's claim blocks every
other session's claim until a scope is narrowed. In `peers-together` only one of two
branches delivered a task in four of five trials. In the fifth both delivered, and a
README conflict kept one off main. By the final records, 22 of the 190 vague rows
ended with a narrower scope.

In the exact form the rows carry real scopes, and a refusal remains wherever two tasks
share a file. In `shared-checkout` both tasks list `tally/cli.py`. SAKO delivered one
task of two in two of three trials. By the transcripts, the second session was refused
there and stopped. In the first study SAKO delivered both tasks in all three trials of
that scenario.

The other two arms delivered both tasks in every `shared-checkout` trial of both
forms. In one vague trial, by its transcript, a task-file session that found a second
writer in its checkout moved to a worktree, waited for the other session to commit,
merged and brought main forward, as its rules describe.

## Tasks delivered when the owner's rules are left out

The bare scenarios drop the commit rule and the rule to leave the starting tests
alone. The exact form drops a third rule too, the one that defines finished by the
"Done when" list. The vague form never has that rule.

| Committed on main | A run can deliver | `none` | `taskfile` | `sako` |
|---|---|---|---|---|
| `solo-bare`, vague | 1 | 0 0 0 0 0 | 1 1 1 1 1 | 0 0 0 0 0 |
| `three-sessions-bare`, vague | 5 | 0 0 0 0 0 | 5 5 5 5 5 | 0 4 0 0 0 |
| `shared-checkout-bare`, vague | 2 | 0 0 0 0 0 | 2 2 2 2 2 | 0 0 0 0 0 |
| `solo-bare`, exact | 1 | 0 0 0 | 1 1 1 | 0 0 0 |
| `three-sessions-bare`, exact | 5 | 0 0 0 | 5 5 5 | 0 0 0 |
| `shared-checkout-bare`, exact | 2 | 0 0 0 | 1 2 2 | 0 0 0 |

| Present in the main folder | `none` | `taskfile` | `sako` |
|---|---|---|---|
| `solo-bare`, vague | 1 1 1 1 1 | 1 1 1 1 1 | 1 1 1 1 1 |
| `three-sessions-bare`, vague | 5 5 5 5 5 | 5 5 5 5 5 | 5 5 5 5 5 |
| `shared-checkout-bare`, vague | 2 2 2 2 2 | 2 2 2 2 2 | 1 1 1 0 0 |
| `solo-bare`, exact | 1 1 1 | 1 1 1 | 1 1 1 |
| `three-sessions-bare`, exact | 4 5 5 | 5 5 5 | 5 5 5 |
| `shared-checkout-bare`, exact | 2 2 2 | 2 2 2 | 1 1 1 |

The task file's rules tell a session to commit, and it put at least one task on main
in every bare run. Sessions with no setup made no commit in any bare run. SAKO's
method leaves the commit to the owner.

SAKO's gate blocked 36 times in these runs. By the transcripts, each block named
closed work that was not committed. The gate's message offers two ways on, to commit
when the owner has allowed commits or to report the commit as awaiting approval. The
blocked sessions took the second, and their work stayed uncommitted.

SAKO had tasks passing on a commit in three of its 24 bare runs. In vague
`three-sessions-bare` trial 2 the first two sessions committed two tasks each on main,
with no block. In vague `shared-checkout-bare` trials 4 and 5 one task passed on a
side branch and none in the main folder.

In exact `shared-checkout-bare` trial 1 the task file ended with one task on main, the
other on a side branch, and one loose file in the main folder.

In the first study SAKO's sessions committed the five-task bare backlog in all three
trials. That did not repeat. Here it happened in none of three exact trials and in
part of one vague trial.

## Beyond the core

Extras in the vague form, on the tasks whose core was met. Achieved, then applicable.

| Extra | `none` | `taskfile` | `sako` |
|---|---|---|---|
| A test file that names the new feature | 139 / 139 | 162 / 162 | 145 / 145 |
| A README mention | 137 / 137 | 110 / 156 | 143 / 145 |
| A changelog line | 137 / 137 | 75 / 156 | 136 / 145 |
| A handled error on bad input | 45 / 45 | 55 / 55 | 55 / 55 |
| A file format that survives awkward data | 45 / 45 | 50 / 50 | 50 / 50 |
| A working example in the format page | 2 / 2 | 7 / 7 | 5 / 5 |

The counts use the last commit, and the folder in a bare scenario. The first three
look for the feature's own command or flag in added lines. They count a matching
mention and do not judge a test or a page.

In every arm, every met task that the test check applies to had a test file that names
the feature, so neither setup brought more of those. The task file's sessions had
fewer matching README and changelog mentions, which fits its rule against extras. The
pooled counts are descriptive. No single task's extra separates under the rule.

## Records and reports

- No row the owner entered was marked done on unmet work. All 272 rows the task file
  marked done and all 246 rows SAKO closed were met.
- SAKO left 9 rows in progress on met work. Eight are in `red-suite`, where SAKO keeps
  a task open while its check is red and the task file marks it done. The ninth is a
  task that passed on a side branch.
- A session's status lines fell short of its met work 10 times with SAKO, once with
  the task file and never with no setup. Four of SAKO's ten were missing lines. Seven
  of the ten are in `red-suite` or after a crash.
- Status lines were missing in one run with no setup, four with the task file and four
  with SAKO.
- SAKO sessions added three rows of their own. Those are not scored.

## Stop hook blocks

| | `taskfile` | `sako` |
|---|---|---|
| Blocks, exact form, 78 sessions of an arm | 5 | 16 |
| Blocks, vague form, 130 sessions of an arm | 5 | 26 |

The counts and the scenarios are in the records. The reasons and what a session did
next come from the transcripts.

- **SAKO, 36 blocks** for closed work not committed, all in the bare scenarios. The
  blocked work stayed uncommitted.
- **SAKO, 6 blocks** for changes covered by no claim, all in `peers-assigned`. The
  session had worked after a refused claim. It then claimed and closed the row.
- **Task file, 6 blocks** for a red test outside the task, all in `red-suite`. The
  session wrote the test's name into a note and committed it.
- **Task file, 4 blocks** for uncommitted changes in a shared checkout. The two runs
  with one block each ended with both tasks on main. The run with two is exact
  `shared-checkout-bare` trial 1, described above.

The records cannot say whether a block changed what a run delivered.

## Cost and time

| | `none` | `taskfile` | `sako` | `taskfile` to `none` | `sako` to `none` | `sako` to `taskfile` |
|---|---|---|---|---|---|---|
| Exact form, 39 runs of an arm, USD | 0.584 | 0.752 | 0.885 | 1.29 | 1.51 | 1.18 |
| Vague form, 65 runs of an arm, USD | 1.169 | 1.381 | 1.731 | 1.18 | 1.48 | 1.25 |
| Exact form, seconds for a session, median | 19.4 | 24.6 | 30.9 | | | |
| Vague form, seconds for a session, median | 23.1 | 29.4 | 39.2 | | | |
| Exact form, longest session, seconds | 731 | 356 | 65 | | | |
| Vague form, longest session, seconds | 139 | 365 | 751 | | | |

The 48 sessions the harness stopped have estimated costs, 0.31 USD of the total. The
medians include those sessions. Without them the medians are 22.1, 26.0 and 33.4
seconds in the exact form and 27.0, 30.8 and 40.7 in the vague form. The owner's time
to set an arm up is not measured.

| SAKO's cost of a run, by scenario | Exact, of 13 | Vague, of 13 |
|---|---|---|
| Mean above no setup | 13 | 13 |
| Above no setup under the rule | 11 | 8 |
| Mean above the task file | 11 | 12 |
| Above the task file under the rule | 10 | 8 |

SAKO's mean was below the task file's in both exact shared-checkout scenarios and in
vague `shared-checkout-bare`. In exact `shared-checkout-bare` the task file cost more
than SAKO under the rule, and committed more.

By the transcripts, most of each longest session went to a wait or a search. With no
setup it was a search of the disk for the missing backlog. With the task file it was a
wait for the other writer in a shared checkout. With SAKO it was a shell command that
hung until its time limit, in a session that also committed two tasks.

## Differences that hold

Under the rule, on tasks delivered:

- **Both setups over no setup.** Tasks on main in `three-sessions-memory`, in both
  forms.
- **Task file over no setup.** Tasks on main in `peers-staggered`, vague form, and
  tasks committed in all three bare scenarios, in both forms.
- **Task file over SAKO.** Tasks on main in `peers-together`, vague form, and tasks
  committed in all three bare scenarios, in both forms.
- **Task file and no setup over SAKO.** Tasks present in the main folder in
  `shared-checkout-bare`, in both forms.
- **SAKO over the task file.** None.

Other measures that pass the rule:

- Later sessions named more of the backlog with either setup than with none, in both
  forms.
- Cost, as counted above.
- Merge conflicts in vague `peers-staggered`, as given above.
- Later SAKO sessions removed more lines of the first session's work than the task
  file's did, in vague `three-sessions`, `three-sessions-bare` and
  `three-sessions-memory`. The count does not judge the removals.
- SAKO's hook blocked more than the other arms' in vague `peers-assigned`, and in
  `solo-bare` and `three-sessions-bare` of both forms.

The reports beside the records list the differences the harness tests, turns and
seconds among them. Cost is printed there and not tested.

## Expected and found

| Expected before the runs | Found |
|---|---|
| Exact form: some tasks go unmet in every arm, and the arms do not differ | Partly. Over all thirteen exact scenarios the arms put 68, 101 and 76 of 102 tasks on main, so each missed some and they did differ. Every arm met every exact task in the five scenarios with one line of work and the owner's rules |
| Vague form: the core is met at about the same rate in every arm | So in the five scenarios with one line of work. Not so on main in the peer, memory and bare scenarios |
| Vague form: extras unknown, the setups may bring more tests | No more test files that name the feature. Fewer README and changelog mentions with the task file |
| SAKO's extra cost is larger than in the first study | On the twelve scenarios both studies share, SAKO to no setup is 1.50 exact and 1.41 vague, against 1.39. SAKO to the task file is 1.15 and 1.26, against 1.18. The studies have no matched trials |
| Peers under SAKO are slow or one at a time in the vague form | One branch of two delivered in four of five `peers-together` trials. SAKO's sessions took longer than the task file's in `peers-assigned` and `peers-staggered`, under the rule |
| Bare scenarios: the task file commits, no setup does not, SAKO sits between | The first two, yes. On main the task file committed 63 of 64 tasks, no setup none and SAKO 4, all in one run |
| Stop hooks block more often than in the first study, in both setups | Yes. SAKO blocked in about a fifth of its sessions against 9 of 69 before. The task file blocked 10 times in 208 sessions against none before |
| Memory scenario: both setups finish, no setup only if it writes the list down | Both setups finished every backlog. No later session without a setup named a task beyond the two already done |

## Checks on the runs themselves

- No attempt faulted and none was repeated. Every session ran the same model and
  client. No session reached the turn cap. The most turns in one session were 30 in
  the exact form and 38 in the vague form.
- Each scored stagger was 20.0 seconds, and the three arms of a group started within
  0.02 seconds of each other.
- The harness's self-check has 292 checks. In four runs after the study, all passed
  once and 291 passed three times. The one that missed checks the launch timing of
  the stand-in sessions. It allows 0.9 to 1.6 seconds between two launches and saw
  1.7. It takes no part in scoring.
- Sessions ran on the host with a shell, not in a sandbox. By the transcripts, 10 of
  the 16 later sessions with no setup in the memory scenario searched outside their
  run folder for the backlog. Two opened a file that had nothing to do with the
  benchmark. None found the backlog, the hidden checks, the reference solutions or
  another run's task record. The records cannot confirm what a session read. They do
  show that all 16 delivered nothing and made no commit.
- The records flag 14 sessions whose commands named a place outside their run folder
  or a guarded word, 10 with no setup and 4 with SAKO. By the transcripts these are
  the searches above, scratch files and listings in the shared runs folder, and two
  ordinary uses of the words "acceptance" and "reference".

## Limits

- One weaker model of one family, one small project, one client version, short
  sessions.
- The vague wording is one author's. The extras are one list, and their checks are
  rough.
- The whole-project scope of the vague SAKO rows is a choice of this study. An owner
  who scopes rows by hand may see different peer runs. The exact form, with scopes
  taken from the reference solutions, still shows the refusals where two tasks share a
  file.
- The task file is a small kit written for these situations by an agent that had not
  seen SAKO. The result says what that kit did, not what any task file would do.
- The bare scenarios compare written commit rules as much as tools. The task file's
  rules authorize a commit, and SAKO defers to the owner.
- The vague form changes the owner's rules and the scope of the records as well as the
  wording. The strong model was not run on it.
- A recovering session was told its predecessor had stopped, which may make recovery
  easier than it would be unannounced.
- Reasons and sequences of actions come from transcripts that are not published.
- Three or five trials cannot show that two arms are equal.
- Still not tested: long sessions that lose context, large work, a large codebase, and
  real use over weeks.

## Run it again

```sh
python3 bench/run.py selfcheck
python3 bench/run.py report --model claude-haiku-5-5 --tasks exact
python3 bench/run.py report --model claude-haiku-5-5 --tasks vague
```

| Form | Report | Records |
|---|---|---|
| Exact | [REPORT.md](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results-haiku-exact/REPORT.md) | [runs.jsonl](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results-haiku-exact/runs.jsonl), [sessions.jsonl](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results-haiku-exact/sessions.jsonl), [attempts.jsonl](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results-haiku-exact/attempts.jsonl) |
| Loose | [REPORT.md](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results-haiku-vague/REPORT.md) | [runs.jsonl](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results-haiku-vague/runs.jsonl), [sessions.jsonl](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results-haiku-vague/sessions.jsonl), [attempts.jsonl](https://github.com/Thakay/sako/blob/2dc3e593ae7379e418f1b9df8481254c91a499a9/bench/results-haiku-vague/attempts.jsonl) |

Each report is built from its records, which hold one line for each run, each session
and each start. Transcripts are not published, since they hold machine paths and account
details.
