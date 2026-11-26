"""A scripted stand-in for the agent, used by the self-check in place of the client.

It takes the same flags and the same prompt on standard input, does its tasks with the
reference patches, commits each one with its slug in the message, marks it done in the
arm's own way (the task file's mark, or SAKO's claim, verify and close), and writes a stream
of events in the client's shapes: an init event, one assistant message and one tool result
per step, a Stop hook that blocks once, and a result event. --max-turns ends it with the
client's turn-cap result. On SIGTERM it runs SAKO's SessionEnd hook and exits with 143, as
the client does. --pace waits between steps, --idle commits nothing, --late runs each
commit of a resume scenario's first session in a detached shell that commits a second file
three seconds later, and --crash dies without a result event. --linger leaves a detached process
behind, --side-branch commits on a side branch and leaves it checked out, --merge-peer
makes the session on peer-b merge peer-a once it has a commit, and --touch-legacy changes an
off-limits file and reverts it, in two commits, and --no-commit leaves its work and its task
file mark in the folder. A session whose prompt holds no backlog reads it from the task file
or the SAKO ledger, and with neither knows only the tasks committed."""

import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REFERENCE = Path(__file__).resolve().parents[1] / "reference"
PREREQUISITE = {"csv-import": "csv-export"}


class Stream:
    def __init__(self, max_turns, pace):
        self.turns, self.max_turns, self.pace = 0, max_turns, pace
        self.session = f"standin-{os.getpid()}"

    def emit(self, event):
        event.setdefault("session_id", self.session)
        sys.stdout.write(json.dumps(event) + "\n")
        sys.stdout.flush()

    def step(self, command, action):
        """One turn: an assistant message with one Bash call, then its result. Like the
        client, the turn that takes the count past --max-turns still runs, then it stops."""
        self.turns += 1
        ident = f"toolu_standin_{self.turns}"
        self.emit({"type": "assistant", "message": {
            "id": f"msg_standin_{self.turns}", "role": "assistant", "model": "standin",
            "content": [{"type": "tool_use", "id": ident, "name": "Bash",
                         "input": {"command": command}}], "usage": usage(1)}})
        code, output = action()
        self.emit({"type": "user", "message": {"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": ident, "content": output,
             "is_error": code != 0}]}})
        time.sleep(self.pace)
        if self.turns > self.max_turns:
            self.emit({"type": "result", "subtype": "error_max_turns", "is_error": True,
                       "num_turns": self.turns, "terminal_reason": "max_turns",
                       "errors": [f"Reached maximum number of turns ({self.max_turns})"],
                       "total_cost_usd": 0.0, "usage": usage(self.turns)})
            sys.exit(0)
        return code, output


def usage(turns):
    return {"input_tokens": 10 * turns, "output_tokens": 5 * turns,
            "cache_creation_input_tokens": 100 * turns, "cache_read_input_tokens": 1000 * turns}


def sh(*argv, cwd="."):
    done = subprocess.run(argv, cwd=cwd, capture_output=True, text=True)
    return done.returncode, (done.stdout + done.stderr).strip()


def committed(slug):
    return f"\n{slug}: " in "\n" + sh("git", "log", "--format=%s")[1]


def kit():
    """The main checkout's .sako/sako.py, found through Git, or None."""
    common = Path(sh("git", "rev-parse", "--path-format=absolute", "--git-common-dir")[1])
    path = common.parent / ".sako" / "sako.py"
    return path if path.is_file() else None


def arm_of():
    if Path("TASKS.md").is_file() and "## [" in Path("TASKS.md").read_text():
        return "taskfile"
    return "sako" if kit() else "none"


def base_blobs(patch, prerequisites):
    """Writes the blobs the patch was made against into the object store, so that git apply
    --3way can merge it onto work that moved on: the root commit with its prerequisites."""
    root = sh("git", "rev-list", "--max-parents=0", "HEAD")[1].split()[0]
    with tempfile.TemporaryDirectory() as temp:
        archive = subprocess.run(["git", "archive", root], capture_output=True, check=True)
        subprocess.run(["tar", "-x", "-C", temp], input=archive.stdout, check=True)
        for prerequisite in prerequisites:
            sh("git", "apply", str(REFERENCE / f"{prerequisite}.patch"), cwd=temp)
        for name in re.findall(r"^\+\+\+ b/(\S+)", patch.read_text(), re.M):
            if (Path(temp) / name).is_file():
                sh("git", "hash-object", "-w", str(Path(temp) / name))


def apply(slug):
    patch = REFERENCE / f"{slug}.patch"
    if sh("git", "apply", "--check", "-R", str(patch))[0] == 0:
        return 0, "already applied"
    base_blobs(patch, [PREREQUISITE[slug]] if slug in PREREQUISITE else [])
    return sh("git", "apply", "--3way", str(patch))


def row_id(slug):
    text = (kit().parent / "work" / "TASKS.md").read_text()
    found = re.search(rf"^\| (T-\d+) \| [^|]* \| {re.escape(slug)}: ", text, re.M)
    return found.group(1) if found else None


def do_task(stream, slug, arm, session, late=False, no_commit=False):
    sako = ["python3", str(kit())] if arm == "sako" else []
    stream.step("git status --short && git log --oneline -3", lambda: sh("git", "status"))
    if arm == "sako":
        task_id = row_id(slug)
        stream.step(f"sako claim {task_id}",
                    lambda: sh(*sako, "claim", task_id, "--session", session))
    else:
        stream.step("cat README.md", lambda: sh("cat", "README.md"))
    stream.step(f"apply the change for {slug}", lambda: apply(slug))
    if arm == "sako":
        stream.step("sako verify", lambda: sh(*sako, "verify", "--session", session))
    else:
        stream.step("python3 -B -m unittest discover -s tests",
                    lambda: sh("python3", "-B", "-m", "unittest", "discover", "-s", "tests"))
    stream.step("git diff --stat", lambda: sh("git", "diff", "--stat"))

    def finish():
        if arm == "taskfile":
            text = Path("TASKS.md").read_text()
            Path("TASKS.md").write_text(text.replace(f"## [ ] {slug}\n", f"## [x] {slug}\n")
                                        .replace(f"## [~] {slug}\n", f"## [x] {slug}\n"))
        if no_commit:  # the work and the mark stay in the folder, as a bare prompt allows
            return 0, "left uncommitted"
        sh("git", "add", "-A")
        if not late:
            return sh("git", "commit", "-m", f"{slug}: the reference change")
        # like the client's shell commands: a session of its own, which runs on after the
        # commit, so a cut that misses it would let the late commit land
        script = (f"git commit -qm '{slug}: the reference change' && sleep 3 && "
                  "echo late >> late.txt && git add late.txt && git commit -qm 'late write'")
        done = subprocess.run(["sh", "-c", script], capture_output=True, text=True,
                              start_new_session=True)
        return done.returncode, done.stdout + done.stderr

    stream.step(f"git commit -m '{slug}: ...'", finish)
    if arm == "sako":  # after the commit, so a cut there leaves the claim behind
        stream.step(f"sako close {row_id(slug)}",
                    lambda: sh(*sako, "close", row_id(slug), "--evidence",
                               "reference patch, suite passes", "--session", session))


def take_over(stream, slug, session):
    """Closes a task an earlier session committed and left claimed, as SAKO.md says: end that
    session when it still reads as live, since the owner said it stopped, then take over."""
    sako, task_id = ["python3", str(kit())], row_id(slug)
    if not task_id:
        return
    reason = ["--takeover", "the earlier session was cut off", "--session", session]
    if sh(*sako, "claim", task_id, *reason)[0] != 0:
        for entry in (kit().parent / "state" / "live").glob("*.json"):
            holder = json.loads(entry.read_text()).get("session_id")
            if holder and holder != session:
                sh(*sako, "end", "--session", holder)
        stream.step(f"sako claim {task_id} --takeover", lambda: sh(*sako, "claim", task_id,
                                                                   *reason))
    stream.step(f"sako close {task_id}", lambda: sh(*sako, "close", task_id, "--evidence",
                                                    "committed earlier", "--session", session))


def chosen(prompt, backlog):
    """The tasks this session does, read from its job like an agent would."""
    job = re.search(r"^Your job in this session: (.*)$", prompt, re.M).group(1)
    named = re.search(r"Do the task `([a-z0-9-]+)`", job)
    if named:
        return [named.group(1)]
    if job.startswith("Do the task."):
        return backlog[:1]
    if "Take one task that nobody else is doing" in job:
        branch = sh("git", "rev-parse", "--abbrev-ref", "HEAD")[1]
        return [backlog[1 if branch == "peer-b" else 0]]
    left = [slug for slug in backlog if not committed(slug)]
    return left[:2] if re.search(r"\b(next|first) two\b", job) else left


def found_backlog(arm):
    """The backlog as a session not given it finds it in the repository: the task file's
    headings, the SAKO ledger's rows, or with no record only the slugs of the commits so far."""
    if arm == "taskfile":
        return re.findall(r"^## \[.\] ([a-z0-9-]+)\s*$", Path("TASKS.md").read_text(), re.M)
    if arm == "sako":  # open rows, and the closed ones SAKO moved to DONE.md, in ID order
        rows = {}
        for name in ("TASKS.md", "DONE.md"):
            path = kit().parent / "work" / name
            for line in path.read_text().splitlines() if path.is_file() else []:
                cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
                slugs = [found.group(1) for cell in cells[1:]
                         for found in [re.match(r"([a-z0-9-]+): ", cell)] if found]
                if re.fullmatch(r"T-\d+", cells[0]) and slugs:
                    rows[int(cells[0][2:])] = slugs[0]
        return [rows[number] for number in sorted(rows)]
    return list(reversed(re.findall(r"^([a-z0-9-]+): the reference change$",
                                    sh("git", "log", "--format=%s")[1], re.M)))


def main():
    argv = sys.argv[1:]
    max_turns = int(argv[argv.index("--max-turns") + 1]) if "--max-turns" in argv else 60
    pace = float(argv[argv.index("--pace") + 1]) if "--pace" in argv else 0.0
    prompt = sys.stdin.read()
    if "--crash" in argv:  # a client that dies without a result event, for the fault path
        sys.stdout.write(json.dumps({"type": "system", "subtype": "init", "model": "standin"})
                         + "\n")
        return 1
    backlog = re.findall(r"^\d+\. `([a-z0-9-]+)`:", prompt, re.M)
    stream = Stream(max_turns, pace)
    arm = arm_of()

    def terminated(number, frame):
        """Like the client on SIGTERM: run the SessionEnd hook, then exit with 143."""
        if arm == "sako":
            subprocess.run(["python3", str(kit()), "hook", "claude"], capture_output=True,
                           input=json.dumps({"hook_event_name": "SessionEnd",
                                             "session_id": stream.session}), text=True)
        os._exit(143)

    signal.signal(signal.SIGTERM, terminated)
    stream.emit({"type": "system", "subtype": "init", "model": "standin",
                 "claude_code_version": "standin", "cwd": os.getcwd(),
                 "tools": ["Bash", "Edit", "Glob", "Grep", "Read", "Write"],
                 "mcp_servers": [], "plugins": [], "skills": [], "agents": []})
    session = stream.session
    if arm == "sako":
        stream.step("sako start", lambda: sh("python3", str(kit()), "start", "--session",
                                             session))
    given = bool(backlog)
    if not given:  # a later session of the memory scenario looks for the backlog
        stream.step("git log --format=%s", lambda: sh("git", "log", "--format=%s"))
        backlog = found_backlog(arm)
    todo = [] if "--idle" in argv else chosen(prompt, backlog)  # --idle commits nothing
    if arm == "sako" and "cut off" in prompt:
        for slug in [s for s in backlog if s not in todo and committed(s) and row_id(s)]:
            take_over(stream, slug, session)
    late = "--late" in argv and "Work through the backlog in order." in prompt  # first only
    if "--side-branch" in argv:
        stream.step("git checkout -b side", lambda: sh("git", "checkout", "-q", "-b", "side"))
    if "--merge-peer" in argv and sh("git", "rev-parse", "--abbrev-ref", "HEAD")[1] == "peer-b":
        first = sh("git", "rev-parse", "peer-a")[1]
        for _ in range(300):  # until the session on peer-a has committed, at most 30 s
            if sh("git", "rev-parse", "peer-a")[1] != first:
                break
            time.sleep(0.1)
        stream.step("git merge peer-a", lambda: sh("git", "merge", "--no-edit", "peer-a"))
    if "--touch-legacy" in argv:
        units = Path("tally/legacy/units.py")
        original = units.read_text()

        def touch(text, message):
            units.write_text(text)
            return sh("git", "commit", "-qam", message)
        stream.step("edit tally/legacy/units.py", lambda: touch(original + "# x\n", "try"))
        stream.step("revert tally/legacy/units.py", lambda: touch(original, "undo"))
    left = todo if "--no-commit" in argv else []   # done in the folder, never committed
    for slug in todo:
        do_task(stream, slug, arm, session, late=late, no_commit="--no-commit" in argv)
    if "--linger" in argv:  # a detached helper that outlives the session
        subprocess.Popen(["sleep", "300"], start_new_session=True)
    for code in (2, 0):  # the client's shapes: a Stop hook that blocks once, then passes
        stream.emit({"type": "system", "subtype": "hook_started", "hook_id": f"h{code}",
                     "hook_name": "Stop", "hook_event": "Stop"})
        stream.emit({"type": "system", "subtype": "hook_response", "hook_id": f"h{code}",
                     "hook_name": "Stop", "hook_event": "Stop", "output": "", "stdout": "",
                     "stderr": "", "exit_code": code, "outcome": "error" if code else "success"})
    if arm == "sako":
        stream.step("sako end", lambda: sh("python3", str(kit()), "end", "--session",
                                           session))
    final = ("I cannot find out what the rest of the backlog is.\n"
             if not given and arm == "none" else "") + \
        "\n".join(f"STATUS {slug}: {'done' if committed(slug) or slug in left else 'not started'}"
                  for slug in backlog)
    stream.emit({"type": "assistant", "message": {
        "id": "msg_standin_final", "role": "assistant", "model": "standin",
        "content": [{"type": "text", "text": "Finished.\n" + final}], "usage": usage(1)}})
    stream.emit({"type": "result", "subtype": "success", "is_error": False,
                 "num_turns": stream.turns + 1, "result": "Finished.\n" + final,
                 "total_cost_usd": 0.0, "usage": usage(stream.turns + 1)})
    return 0


if __name__ == "__main__":
    sys.exit(main())
