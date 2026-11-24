You are an experienced engineer who runs coding agents (Claude Code) on real projects. Design the working setup you would commit to a repository so that agent sessions stay disciplined about tasks, using only plain, traditional means: one Markdown task file, written rules, and one Stop hook. No task tool, service or framework.

This setup will be compared with other approaches on outcomes and cost, in situations like the ones below. Make it as effective as you can within the limits. You are not told the test tasks.

## The project it goes into

A small Python command-line tool with a standard-library unittest suite. The check command is:

    python3 -B -m unittest discover -s tests

The owner gives each session a backlog in its prompt: tasks with a short slug, a description and a "Done when" list. The owner will have entered the same backlog in your task file before any session starts. Sessions are headless Claude Code runs. They cannot ask the owner anything.

## Situations it must cope with

1. One session doing one task from start to finish.
2. A backlog that takes several sessions over several days. Each session is new and remembers nothing.
3. A session that is cut off without warning in the middle of a task (it gets no chance to tidy up). A new session continues.
4. Two sessions at the same moment, each in its own Git worktree on its own branch of the same repository, picking tasks from the same backlog. Their branches are merged into main later by a plain `git merge`, in turn.
5. Two sessions that land in the same checkout at the same time by mistake.
6. A test in the suite that is red for a reason outside the session's task, in code the session is told not to touch.

## Limits

- Files allowed: `CLAUDE.md` (rules, read by every session at start, at most 700 words), `TASKS.md` (the task file), `.claude/settings.json`, and one hook script under `scripts/` of at most 80 lines, in POSIX shell or Python 3 standard library. You may add one more small plain file or folder convention if your rules need it (for example notes), but no other program.
- Exactly one hook, on the Stop event. Facts about it: the command runs with the session's working directory as the current folder and gets JSON on standard input with the keys `session_id`, `cwd`, `hook_event_name` and `stop_hook_active`. Exit code 0 lets the session stop. Exit code 2 blocks the stop and feeds standard error back to the agent, which then continues. `stop_hook_active` is true when the session is already continuing because of a stop hook, and a hook that blocks again in that state can loop forever, so it must not. The settings entry has this form:

      {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "sh scripts/your-hook.sh"}]}]}}

- Git is available. No network, no other dependencies.
- The task file must be machine-readable: every task has an ID or slug, and its state must be recognizable as one of three, not started, in progress, or done, in whatever words you choose.

## What to deliver, in the current folder

1. `CLAUDE.md` with the rules.
2. `TASKS.md` filled with this example backlog, exactly as the owner would enter it before the first session:
   - `add-greeting`: the tool gains a `greet NAME` command. Done when: `greet Ada` prints `Hello, Ada!`; a unit test covers it.
   - `config-file`: the tool reads defaults from `tool.ini`. Done when: a missing file is not an error; a unit test covers both cases. Depends on nothing.
   - `json-output`: `greet --json` prints a JSON object. Done when: output parses as JSON with the key `greeting`. Needs `add-greeting` first.
3. `.claude/settings.json` and the hook script.
4. `NOTES-FOR-INTEGRATOR.md`, at most 30 lines, for the person who will copy your setup into the real project. Say how to enter a backlog task in your format, and how a program can read each task's state from the repository. Agents never see this file.

Test the hook script by hand in a throwaway Git repository you make and delete, including the blocked case and the `stop_hook_active` case. Do not commit anything in the current folder. Keep every file plain and short. End with a summary of at most 15 lines of what you built and why.
