# Integrating this setup
Copy `CLAUDE.md`, `TASKS.md`, `scripts/stop-check.sh`. If `.claude/settings.json` is absent
(the author session was refused that write), create it with exactly this line:

    {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "sh scripts/stop-check.sh"}]}]}}

Replace the example tasks and commit all on main first. Sessions need Bash permission
for git, ps and python3, and a Git user name and email.

## Entering a task

Append a block with a blank line before and after it:

    ## [ ] my-slug

    One-line description.

    Needs: other-slug, third-slug      (or: nothing)

    Done when:
    - first condition
    - second condition

Slugs: lowercase letters, digits, hyphens. Keep blank lines; they avoid merge conflicts.

## Reading the state
Each task is one line matching `^## \[([ ~x])\] ([a-z0-9-]+)$` in `TASKS.md`:
space = not started, `~` = in progress, `x` = done. For a branch, read
`git show BRANCH:TASKS.md`; before merging, take the furthest state of all branches.
Claims are local refs `refs/claims/<slug>`, not files; not needed to read a state.
