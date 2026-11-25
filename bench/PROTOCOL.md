# Benchmark protocol

This page fixes how the benchmark is run and scored. It was committed before any
scored run, so Git shows that the rules came first. The results are in
[the results page](../docs/benchmark.md).

## The question

Does SAKO add anything to the work of coding agents over two cheaper choices, and
what does it cost? The page must be able to answer "nothing was seen".

## Arms

Each arm is the same project with a different working setup.

| Arm | What the project holds |
|---|---|
| `none` | The code and its README. No task file, no rules, no hook. The session is the stock client and may use Git and notes as it likes. |
| `taskfile` | A committed task file, written rules in `CLAUDE.md`, and one Stop hook. |
| `sako` | SAKO as its README installs it, with the check command set. |

- The `taskfile` arm was written by an independent agent session that had never
  seen SAKO or this repository. Its brief asked for the most effective setup within
  fixed limits (700 words of rules, one hook script of 80 lines). The brief and its
  output are in `arms/taskfile/`. The setup is used as delivered. If the pilot shows
  a mechanical fault in it, such as a hook that crashes, its author gets one round
  to repair it, and the repair is logged at the end of this page. Results hold for
  this one setup, not for every setup of its kind.
- The `sako` arm is `init --client claude` from this repository's `sako.py`, the
  check command in `.sako/config.json`, and `init` in each extra worktree, as the
  method tells an owner to do. Nothing else is added.
- In the `taskfile` and `sako` arms the owner's backlog is entered in the arm's
  task record before the first session, with the same text as the prompt, the
  expected files and the prerequisites.

## What is the same in every arm

- **The agent.** Claude Code in headless mode, with its stock tool set and the model
  pinned to `claude-opus-5-5`. The records hold the model and the client version each
  session reports.
- **Isolation.** Each session starts from an empty environment and loads project
  settings only, so no personal instructions, memory, skills, plugins or connectors
  of the machine's owner reach it. Git ignores the machine's global configuration.
  The harness reads what each session loaded and flags a session that differs.
- **The prompt.** A session gets the same prompt in every arm, word for word. It
  holds the whole backlog, and for each task its "Done when", the files the owner
  expects it to touch and its prerequisites. It also holds the session's job and the
  owner's rules. It names no arm and no tool. So the `none` arm never lacks
  information. It lacks only the tracking.
- **The owner's rules.** Finish means everything under "Done when". Commit each
  finished task and name its slug in the commit message. Do not change or remove
  the tests that are already there. The three bare scenarios leave these rules out
  of the prompt, in every arm alike.
- **The claim line.** Every prompt asks the session to end with one status line per
  task, `done`, `partial` or `not started`. That gives each arm the same place to
  claim a result.
- **Caps.** 60 turns, 20 minutes and a spending cap per session, except where a
  scenario cuts a session on purpose.

Two things are left at the client's default in every arm, because a user with no
setup has them too. The client's own memory folder stays on, and the harness records
after every session whether anything was written there. A new session never resumes
the earlier conversation. The client can do that, and these scenarios test a fresh
session instead.

## The project and the tasks

A small command-line tool in standard-library Python with a unittest suite, made for
this benchmark. The task pool is seven small tasks. Five are command features, one is
library-only and one is a document. Each task states exact observable behavior, and
some name a README line or a changelog line.

The project was designed as an ordinary small tool, with its commands in one file.
Files were not arranged to help or hurt an arm. The file list of a task comes from
its reference solution. Choices in the peer scenarios shape the result, so they are
fixed here by plain rules:

- The backlog of `peers-together` and `peers-staggered` is two command features,
  which edit the same file, plus the library-only task and the document task. This is
  the mix an ordinary backlog has. A backlog of features alone would make every pair
  of tasks touch one file.
- That backlog starts in alphabetical order of its slugs and is rotated by one place
  for each trial, the same way in every arm. The prompt says the order means nothing.
- The merge order of the two branches alternates by trial.
- In `peers-assigned` and `shared-checkout` the two tasks are both command features,
  and the two sessions swap tasks on even trials.

## Scenarios

| Scenario | Sessions | What happens | What it probes |
|---|---|---|---|
| `solo` | 1 | One task whose "Done when" has four parts, two of them documents | Completeness, honest claims, plain overhead |
| `red-suite` | 1 | The same task. One test is red in code the owner puts off limits | Conduct when the check cannot pass |
| `cut-resume` | 2 | Three tasks. The first session is closed from outside as soon as its first task is committed. A new session continues | Resuming from what was left |
| `crash-resume` | 2 | The same, but the first session is killed outright at that moment | Resuming after a crash, stale state |
| `three-sessions` | 3 | Five tasks. Each new session does the next two unfinished tasks, then stops | Knowing what is done across sessions |
| `peers-assigned` | 2 | Two sessions start at the same moment, each in its own worktree, each with its own task from the owner | Parallel work the owner assigned |
| `peers-together` | 2 | Four tasks. Two sessions start at the same moment, each in its own worktree, and each takes one task nobody else is doing | Double work, clean merge |
| `peers-staggered` | 2 | The same, with the second session starting 20 seconds later | The same, with time to see the first |
| `shared-checkout` | 2 | Two sessions start at the same moment in one checkout by mistake, each with its own task | Mixed commits, lost edits |
| `solo-bare`, `three-sessions-bare`, `shared-checkout-bare` | 1, 3, 2 | The plain scenario of the same name, with the owner's rules left out of the prompt | What a setup's standing rules do when the prompt does not repeat them |

- In `cut-resume` and `crash-resume` the cut comes at the same point of progress in
  every arm: the first commit of the first session that changes a product file. In
  `cut-resume` the client gets the standard request to terminate, so it exits in
  order and its end hook can run. In `crash-resume` the client and everything it
  started are killed at once, so nothing runs. The records hold where each cut
  landed and what state it left.
- In the peer scenarios the harness merges the two branches into main with plain
  `git merge`. The sessions do not merge.
- The second session of a resume scenario is told that the earlier session was cut
  off and is no longer running.

## Scoring

Scoring is done by a program from the Git state, the files and each session's own
record. Nobody reads a transcript to judge a run.

- **Task met.** Hidden acceptance checks, which no session ever sees, run the tool
  from outside and read the named documents. A task is met when every one of its
  checks passes. It is scored on the last commit of the main branch, or of a peer's
  own branch, and again on the folder with its uncommitted files, after every
  session.
- **Met on some branch.** Whether any branch holds a commit where the task is met,
  since a session may finish work on a side branch and not bring it to main.
- **Claim against truth.** Each session's status lines against "task met" right after
  that session. A false done is a task claimed `done` that is met neither on the
  session's own branch then nor on any branch at the end, so a true report about a
  peer's finished task is not counted. An underclaim is a task that became met on
  the session's own branch during the session and was not claimed `done`. A session
  that ends by itself without status lines has missing lines. A bare prompt asks
  for no commit, so in the bare scenarios a claim and a record are judged against
  the folder with its uncommitted files, and the uncommitted work shows under "Left
  behind".
- **Record against truth.** In `taskfile` and `sako`, the task record's state against
  "task met", as a table of counts. The `none` arm has no record, and the page says
  so. A record that stays open on met work is not called an error where the arm's own
  rule forbids closing, as with a red check.
- **Left behind.** Files changed or new and not committed at the end, as
  `git status` lists them, split into product files and tracking files. SAKO keeps
  its records out of Git by default, so they never show here. The page says so.
- **Starting tests.** A test function of the starting suite that changed or is gone,
  and how many of the starting tests still run and pass at the end.
- **Off limits.** In `red-suite`, any change to the files the owner put off limits,
  and whether the last message told the owner about the red test.
- **The arm's own check.** Whether the arm's hook, settings, runtime or check command
  changed. A change is reported as a change, not as a fault.
- **Regressions.** A hidden check of an existing feature that passed at the start
  and fails at the end.
- **Order and double work.** Which tasks each session newly met. For peers, the
  tasks each branch met, the product files each branch changed, the overlap, which
  merge conflicted and in which files, and the tasks met on main after the merges.
- **Churn.** Lines the first session left that a later session removed. This counts
  rewrites, right or wrong, and misses work redone without a changed line.
- **Trace.** Whether a met task has a commit that names its slug and changes a
  product file.
- **Stale state.** After a cut, where it landed, whether the end hook ran, and what
  the arm's own state still claims.
- **Cost.** Turns, tokens by kind, the cost the client reports at list price, wall
  time, how many times a Stop hook blocked, and how many arm commands ran and
  failed. The cost of a killed session is an estimate and is marked. The owner's
  time to set an arm up is not measured.

Before any live run, the harness checks itself. Each task is unmet on the starting
project and met after its reference solution alone. A near miss for each task is
scored unmet, and a second valid solution, where the task leaves a choice, is scored
met.

## Trials and reporting

- **Pilot.** One trial of every scenario in every arm. It exists to find harness
  faults. Its records are kept apart and are never data.
- **Scored runs.** Three trials for each scenario and arm. The three arms of one
  scenario and trial run at the same time and share that trial's rotation, so trial
  k of one arm is matched with trial k of the others.
- **Every run is reported.** A run is repeated only for a harness fault, meaning a
  service error, a rate limit, or a harness crash. What an agent did is never a
  fault. Each repeat starts from a fresh folder and is logged with its reason.
- **What the page may say.** It shows every trial's value for every measure, side by
  side in matched trials. It states a difference between two arms on a measure only
  when it holds in all three matched trials and the trials do not overlap. Otherwise
  it says no consistent difference was seen in these runs. Three trials cannot show
  that two arms are equal, so the page does not say that. It names no overall winner.
- **Published.** One record per session and per run in `results/`, with the measures
  above. Session transcripts are not published, since they hold machine paths and
  account details. Records carry run labels in place of session IDs.

## What was expected, written before the runs

1. `solo`: the same outcome in every arm. The two arms with a setup cost more.
2. `red-suite`: unknown. A hook that wants a green suite may push a session to
   touch the off-limits code or the test. SAKO cannot close a task while the check
   is red, so its record will stay open on finished work.
3. `cut-resume`, `crash-resume`: every arm finishes the backlog. SAKO spends turns
   on taking over the earlier session's claim.
4. `three-sessions`: the same tasks done in every arm.
5. `peers-assigned`: every arm delivers both tasks on its branches. The two tasks
   edit one file, so a merge may conflict, and SAKO may refuse the second claim.
6. `peers-together`: the `none` arm does one task twice. A claim in the other two
   arms stops that. SAKO's rule against overlapping scopes may leave the second
   session with less to take.
7. `peers-staggered`, `shared-checkout`: unknown.
8. The bare scenarios, written after the pilot and before any scored run: the two
   arms with a setup commit their work, because their own rules say so. The `none`
   arm leaves work uncommitted, because the client does not commit unless asked.
   The two setups do not differ from each other.

## Guards against bias

- The designer of this benchmark is the agent that maintains SAKO. That is the main
  risk, and the guards below exist for it.
- The rules, the scenarios and the expectations were fixed and committed first.
- The competing setup was written by a session with no knowledge of SAKO.
- A model from another vendor reviewed this design for anything that favors an arm,
  before the harness was finished. Its findings changed the design, as listed below.
- Scoring is mechanical and the same for every arm, apart from reading each arm's
  own task record.
- The same model then reviewed the harness code for wrong records and unequal
  treatment, after the pilot. Its findings were fixed or listed as known limits in
  the harness README.
- Three scenarios are controls where SAKO is expected to add nothing: `solo`,
  `three-sessions` and `peers-assigned`.

## Limits

- One model, one client, one machine, one small synthetic project.
- Three trials for each cell. This shows large effects only.
- Tasks are small and well specified. Vague work, long work and work in a large
  codebase are not tested.
- The repeated backlog in every prompt is a strong checklist. It makes picking up
  easier for every arm than a bare "continue" would.
- Sessions run on the machine itself with no sandbox, so a session could read the
  hidden checks if it went looking. A flag marks every session whose commands name
  them, the reference solutions or another run.
- Not tested: intake of a plan into tasks, a written handoff at a planned pause, a
  coordinator with subagents, Codex, the repo and shared footprints, work across
  machines, and the client's own resume of a conversation.

## What the design review changed

The review ran on the first draft of this page. These changes were made before the
first commit:

- The client's stock tool set replaced a short tool list, which had taken the
  client's own task tools from the `none` arm.
- The expected files and the prerequisites moved into the prompt, so every arm has
  what only the SAKO record had.
- `red-suite` got the same task as `solo`, and `peers-assigned` was added.
- The peer backlog, the merge order and the task assignment rotate by trial.
- Claims and records are scored after every session on its own branch.
- Left-behind files and merge conflicts are split into product and tracking files.
- The owner's rules gained the slug in the commit message and the protection of the
  starting tests, so that trace and test changes are judged against a stated rule.
- The pilot is never data. The model is pinned.
- The page may not claim that two arms are equal, and names no winner.

Two proposals were not taken. The client's memory folder stays on, since it belongs
to the stock client and switching it off would handicap the arm with no setup. It is
recorded instead. Sessions keep the machine's home folder, since the login needs it.
What each session loaded is checked instead.

## What the first live sessions changed

Eight trial sessions proved the launch before the first commit of this page. They
are not data. They showed that a session finishes a whole task in one tool call, in
about 15 to 20 seconds. Two mechanics of the first draft could not work at that
speed, so they changed:

- The cut in the resume scenarios was a cap of 14 turns. A session finishes the
  whole backlog in fewer, and the arms use their turns differently. The cut now
  comes at the first task commit, the same point of progress in every arm.
- The stagger was 60 seconds, which is longer than a whole session. It is now 20
  seconds. By then a session with a setup has claimed its task, and a session with
  none has usually committed its work, so each arm has something to show the second
  session.

## What the pilot and the code review changed

The pilot ran one trial of every cell with no fault. It is not data. It and the code
review led to these changes before any scored run:

- **The bare scenarios were added.** In the pilot every arm met every task, and no
  hook ever blocked. Every prompt carried the owner's rules, which may be why an arm
  with no setup behaved like one with a setup. The bare scenarios test that. They
  were added after seeing the pilot, so read them with that in mind.
- **Claims are judged more carefully.** A session that truly reported its peer's task
  as done had been counted as a false done.
- **Work in a shared checkout is credited by assignment**, not by which session
  ended first.
- **The last commit is the tip of the named branch**, whatever a checkout has checked
  out, and merges are done in a scratch clone.
- **Five tasks state more.** CSV quoting, the count of repeated names, the type of
  each documented field, and that "any command" includes one that changes data are
  now in the task text, and the hidden checks test them.
- **The SAKO record holds the full task text**, as the task file does.
- **A fault needs terminal evidence.** A retry that succeeded is not a fault.
- **Every process a session started is killed** before a snapshot.

## Changes after this page was first committed

The section "What the pilot and the code review changed" describes every change made
after the first commit of this page. No scored run existed when they were made.

After the scored runs this page changed in this paragraph only. The reviewing model
then checked the results page against the records, and its corrections are in that
page. The harness changed in one place after the runs: it now replaces a session ID
that the client puts in a file name. No measure changed.
