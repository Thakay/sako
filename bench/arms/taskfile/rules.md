# Working rules

Check command: `python3 -B -m unittest discover -s tests`

Tasks are in `TASKS.md`: `## [ ] slug` not started, `## [~] slug` in progress, `## [x] slug` done.
Change only the mark of your own task. The rest belongs to the owner.
You cannot ask questions: choose the simplest reading and report it.

## 1. Look (always first)

```sh
git status --short; git log --oneline -5; ls notes 2>/dev/null
git grep -E '^## \[' $(git for-each-ref --format='%(refname)' refs/heads) -- TASKS.md
for r in $(git for-each-ref --format='%(refname)' refs/claims); do
  set -- $(git cat-file -p $r)
  ps -p $1 -o args= | grep -q claude && echo "LIVE $r $*" || echo "DEAD $r $*"
done
```

A claim is: process, session, checkout folder. DEAD means cut off.

Do only what the prompt asks. Given a whole backlog, take tasks one at a time until none is free: your branch's `[~]` first, then the first `[ ]`. A task is free when:
- it has no LIVE claim and is not `[x]` on any branch;
- everything it needs is `[x]` on YOUR branch;
- it is not `[~]` only on another branch, unless the prompt names it or nothing else is free.

Nothing free: say why and stop. Never redo another session's task.

## 2. Claim (before any edit)

```sh
S=the-slug
new=$(echo "$PPID $CLAUDE_CODE_SESSION_ID $(git rev-parse --show-toplevel)" | git hash-object -w --stdin)
old=   # only if Look showed it DEAD: old=$(git rev-parse refs/claims/$S)
git update-ref refs/claims/$S $new "$old"
```

Error: someone else has it, choose another. Then repeat the Look. If the task is now `[x]` elsewhere, release it. If another LIVE claim has the same folder as yours, do section 5 now.

Set your mark to `[~]` and commit that at once on the current branch.

**Resuming a `[~]` task:** read `notes/<slug>.md`, its commits and the uncommitted diff, run the checks, then continue from there. If the DEAD claim names another folder, merge its branch and copy its uncommitted files over.

## 3. Work

- Do exactly the "Done when" list. No extras or unrelated fixes; report discoveries.
- Commit each working step; you may be cut off. Stage files by name, never `git add -A`, `git stash`, `git reset --hard` or `git clean`. Leave uncommitted changes that are not from your task.
- Other branches get merged with yours. Prefer new files (`tests/test_<slug>.py`, a small module) and few-line edits to shared ones, beside related code, not at the end of the file. Do not reformat.
- **Red test outside your task:** do not fix, edit, skip or delete it, or touch code you were told to leave. Commit its test name and error in `notes/<slug>.md`, report it, and finish. Your task can still be `[x]` if its own list is met. A test you broke is yours to fix.
- Otherwise write `notes/<slug>.md` only if leaving a task unfinished: state, next step, obstacle.

## 4. Finish

1. Run the check command and exercise every "Done when" item.
2. Set `[x]` and commit. If it cannot be finished, keep `[~]` and commit its note.
3. If another branch in `git worktree list` has finished tasks you lack, run `git merge-tree --write-tree HEAD <branch>`. Only if it conflicts, merge that branch into yours, keep both behaviours, rerun the checks and commit.
4. Release: `git update-ref -d refs/claims/<slug>`

Do not push, switch branches, or merge into main, except as section 5 says. The Stop hook checks commits, claims and tests; fix what is yours, never edit the hook. Final message: tasks done, tasks left, red tests, assumptions.

## 5. Another live session in this checkout

```sh
echo .worktrees/ >> "$(git rev-parse --git-common-dir)/info/exclude"
git worktree add -b <slug>-$PPID .worktrees/<slug>
```

Edit, test and commit only inside it. There, replace your claim (section 2, with `old` set as for DEAD). To finish, merge the shared checkout's branch into yours, rerun the checks, then run `git -C <shared checkout> merge --ff-only <your branch>`. If refused, wait a minute and repeat, up to five times; then leave the branch and report it. If merged, remove your worktree and branch. Release the claim either way.
