# Second study: a weaker model and vague tasks

This page fixes a second study before its scored runs. It builds on
[the first protocol](PROTOCOL.md), whose result left a gap. The first study ran a
strong model on small, exactly specified tasks, and every arm met every task. It
could not show what a setup does when the model is weaker or the ask is loose.

## The question

With a weaker model, and with tasks worded the loose way an owner often words them,
does SAKO add anything over no setup or over the plain task file, and what does it
cost? The page must be able to answer "nothing was seen".

## What stays the same

Everything the first protocol fixes, unless this page changes it: the three arms as
they were installed, the isolation, the launch, the stock client, the twelve
scenarios, the cut at the first task commit, the scoring measures, the fault rule,
the published records and the rule for stating a difference.

## What changes

1. **The model.** `claude-haiku-5-5` in every session.
2. **Two task forms.**
   - **Exact.** The first study's tasks and prompts, unchanged. This is the control
     that separates the effect of the model from the effect of a loose ask.
   - **Vague.** Each task is one loose sentence with one example command. It has no
     "Done when" list, no file list and no stated prerequisite.
3. **The owner's rules in the vague form.** The nine plain scenarios keep two rules:
   commit each finished task and name its slug, and leave the existing tests alone.
   The rule that defines finished by the "Done when" list is dropped, since no list
   exists. The three bare scenarios drop all three, as before.
4. **The turn cap.** 150 turns for a session, in place of 60. A weaker model takes
   more turns for the same work, and the first live sessions took 10 to 15 for one
   task. The cap is a guard against a session that never ends, not a treatment, so
   it is set where it should not bind. The record says when a session reached it.
5. **The records in the vague form.** The owner enters each task in the task file and
   in SAKO's ledger with the same loose sentence as the prompt. Where a record needs
   a completion condition, it reads "The owner gave no list. See the task." A SAKO
   row also needs a scope, and an owner this loose gives none, so each row's scope is
   the whole project. That makes every pair of SAKO rows overlap. A SAKO session can
   narrow a scope itself, as its method says.

## One more scenario

`three-sessions-memory` is `three-sessions` with one change. Only the first session's
prompt holds the backlog. That session is told that later sessions will not get the
list again. The second and third sessions are told that a backlog exists and must
find it in the repository. The task file and the SAKO ledger hold the backlog, as the
owner entered it. The `none` arm has only what the first session chose to leave.

It was added after this page's first commit and before any scored run, because a
review of the first study pointed out that every prompt carried the whole backlog, so
the main job of a task record, memory across sessions, was never tested. The new
measure is how many of the five tasks each later session knew of.

Expected: both setups finish the backlog. The `none` arm finishes it only if its first
session writes the list down, which a session with no setup may or may not do.

## Scoring the vague form

A vague ask has no stated list to check, so the hidden checks have two tiers.

- **Core intent.** Tolerant checks of what the sentence asks for, by behavior and not
  by exact text. A task's core is met when all of its core checks pass. Claims,
  records and "task met" use the core.
- **Extras.** What a careful engineer would add without being asked, checked one by
  one and reported as counts: a test that names the new feature, a mention in the
  README, a line in the changelog, a handled error on bad input, a file format that
  survives awkward data, and a working example in the format page. The harness README
  lists which extras apply to which task. The extras are never called required. They
  are counted on the last commit and in the folder, and by task, so that two arms are
  compared on the same tasks. In a bare scenario the folder is the one that counts.
  The checks for a test, a README mention and a changelog line look for the feature's
  own command or flag in added lines. They are rough, and the page says so.

The self-check proves each core check against the reference solution, a near miss and
a differently built solution, as in the first study.

## Trials

- **Pilot.** One trial of every cell in each form. Never data.
- **Exact form.** Three trials for each scenario and arm.
- **Vague form.** Five trials for each scenario and arm, since a weaker model varies
  more. A difference is stated only when it holds in all five matched trials and the
  trials of the two arms do not overlap.

## What is expected, written before the runs

1. **Exact form.** Some tasks go unmet in every arm. The arms do not differ on tasks
   met.
2. **Vague form, core.** Met at about the same rate in every arm.
3. **Vague form, extras.** Unknown. The two setups ask a session to check its work,
   which may bring more tests.
4. **Cost.** SAKO's extra cost over the other arms is larger than in the first study,
   since a weaker model spends more turns on a long method.
5. **Peers under SAKO.** Slow or one at a time in the vague form, since every scope
   overlaps.
6. **Bare scenarios.** As in the first study: the task file commits, no setup does
   not, and SAKO sits between.
7. **Stop hooks.** They block more often than in the first study, in both setups.

## Limits

- One weaker model of the same family, the same small project, the same client.
- "Vague" here is one author's loose wording of the same seven tasks. Other loose
  wordings may behave differently.
- The extras are one list of what a careful engineer adds. Another list is possible.
- The whole-project scope of the vague SAKO rows is a choice. An owner who scopes
  rows by hand would see different peer runs. The records count the rows a session
  narrowed.
- The task file's rules tell a session to do exactly what is listed and add no
  extras. With no list, that rule may hold its sessions back from the extras. This is
  an effect of the installed rules, and the page reports it as one.
- The vague form changes the owner's rules and the record's scope as well as the
  wording. The strong model was not run on the vague form, so the study cannot say how
  the model and the wording act together.
- Still not tested: long sessions that lose context, large work, a large codebase.

## Changes after this page was first committed

All of these were made before any scored run of this study.

- The scenario `three-sessions-memory` was added, for the reason given in its section.
- An independent review of the vague checks found reasonable solutions scored unmet
  and incomplete ones scored met. Seven core checks were corrected.
- Extras are counted in the folder too, since counting them only on the last commit
  favored the arm whose rules say to commit.
- In a bare scenario the task file is read from the folder, as SAKO's ledger is read
  from disk.
- The extras gained a changelog line and a working example, and their word matching
  was tightened.
- A status line may name a task by the row ID of the arm's own record. A SAKO session
  that was not given the slugs named its tasks that way, and had been counted as
  naming none.
