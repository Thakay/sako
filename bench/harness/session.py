"""Launching one session in its own process group, streaming its output to a private
transcript, cutting it at a turn count or the wall clock, and reading facts from the stream."""

import json
import os
import re
import shutil
import signal
import subprocess
import threading
import time

from harness.common import REPO, git, is_tracking

MODEL = "claude-opus-5-5"
CLIENT_FLAGS = ["-p", "--model", MODEL, "--output-format", "stream-json", "--verbose",
                "--include-hook-events", "--setting-sources", "project,local",
                "--strict-mcp-config", "--permission-mode", "acceptEdits",
                "--allowedTools", "Bash", "Read", "Edit", "Write", "Glob", "Grep",
                "--permission-prompts", "none", "--no-session-persistence"]
WALL_LIMIT = 20 * 60
POLL = 0.1           # seconds between two looks at Git for the cut
TERM_WAIT = 15.0     # seconds from SIGTERM to SIGKILL, at a cut or at the wall clock
# list prices in US dollars per million tokens of the pinned model; the client's own costs
# match them, with its cache writes kept for one hour
PRICES = {MODEL: {"input": 4.0, "output": 20.0, "cache_write_5m": 5.0, "cache_write_1h": 8.0,
                  "cache_read": 0.2}}
STATUS = re.compile(r"^\s*STATUS ([a-z0-9-]+): (done|partial|not started)\s*$", re.M)
COMMIT_LINE = re.compile(r"^\[[^\]\s]+(?: \(root-commit\))? ([0-9a-f]{7,40})\] ", re.M)
HEX = re.compile(r"(?<![0-9a-zA-Z])([0-9a-f]{7,40})(?![0-9a-zA-Z])")
GIT_COMMIT = re.compile(r"\bgit\b[^|;&\n]*\bcommit\b")
ARM_COMMAND = {"sako": re.compile(r"sako\.py\b|\buvx\s+sako\b"),
               "taskfile": re.compile(r"refs/claims")}
SERVICE = re.compile(r"API Error|rate.?limit|overloaded|\b(429|500|502|503|504|529)\b",
                     re.IGNORECASE)

def command(agent, env, max_turns, budget):
    """The launch line: an empty environment with this machine's home, user and path, Git
    without global settings, the updater off, and the client's fixed flags."""
    keep = ["HOME", "USER", "PATH", "LANG", "GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM"]
    return ([shutil.which("env") or "/usr/bin/env", "-i"]
            + [f"{name}={env[name]}" for name in keep] + ["DISABLE_AUTOUPDATER=1"]
            + list(agent) + CLIENT_FLAGS
            + ["--max-turns", str(max_turns), "--max-budget-usd", str(budget)])


def process_table():
    """{pid: (parent pid, start time)} from /proc."""
    table = {}
    for name in os.listdir("/proc"):
        if not name.isdigit():
            continue
        try:
            with open(f"/proc/{name}/stat", encoding="utf-8", errors="replace") as handle:
                fields = handle.read().rsplit(")", 1)[1].split()
            table[int(name)] = (int(fields[1]), int(fields[19]))
        except (OSError, IndexError, ValueError):
            continue
    return table


def descendants(pid):
    """[(pid, start time)] of every process below pid. The client starts its shell commands
    in process groups of their own, so a signal to its group alone misses them."""
    table, out, todo = process_table(), [], [pid]
    while todo:
        parent = todo.pop()
        for child, (ppid, started) in table.items():
            if ppid == parent:
                out.append((child, started))
                todo.append(child)
    return out


def signal_quietly(pid, sig, group=False):
    try:
        (os.killpg if group else os.kill)(pid, sig)
    except (ProcessLookupError, PermissionError):
        pass


class Launch:
    """One running session. The reader thread writes every line to the transcript as it
    arrives and counts turns and tool calls, as the client counts turns: each tool call or
    text block. With a cut, the wait loop polls Git about every 0.1 seconds, without optional
    locks, for the first commit on the session's checkout since the session started that
    changes a product file, and cuts there. A "term" cut sends SIGTERM to the client alone,
    then SIGKILL to whatever it started that still runs once it exited, or to the whole tree
    if it has not exited 15 seconds later. A "kill" cut sends SIGKILL at once to the client,
    its group and every process it started."""

    def __init__(self, argv, cwd, prompt, transcript, errors, cut=None, env=None,
                 wall=WALL_LIMIT):
        self.argv, self.cwd, self.prompt = argv, cwd, prompt
        self.transcript, self.errors = transcript, errors
        self.cut_mode, self.env, self.wall = cut, env, wall
        self.messages = set()       # assistant message IDs seen
        self.turns = 0              # tool calls and text blocks, as the client counts turns
        self.calls = 0              # tool calls seen
        self.ended_by = "exit"
        self.cut = None             # what the harness recorded when it cut the session
        self.lock = threading.Lock()

    def start(self):
        self.start_head = self.head() if self.cut_mode else ""
        self.seen_head = self.start_head
        self.started = time.monotonic()
        self.err_handle = open(self.errors, "wb")
        self.process = subprocess.Popen(self.argv, cwd=self.cwd, stdin=subprocess.PIPE,
                                        stdout=subprocess.PIPE, stderr=self.err_handle,
                                        start_new_session=True)
        self.reader = threading.Thread(target=self.read, daemon=True)
        self.reader.start()
        try:
            self.process.stdin.write(self.prompt.encode("utf-8"))
            self.process.stdin.close()
        except OSError:
            pass
        return self

    def kill(self, sig=signal.SIGKILL):
        signal_quietly(self.process.pid, sig, group=True)

    def kill_tree(self):
        """SIGKILL to the client, its group and every process it started, whatever group they
        are in. The tree is frozen with SIGSTOP from the top first, so nothing in it can start
        another process before the kill. Returns how many processes besides the client were
        killed."""
        frozen = {self.process.pid}
        signal_quietly(self.process.pid, signal.SIGSTOP)
        while True:
            new = [pid for pid, _ in descendants(self.process.pid) if pid not in frozen]
            if not new:
                break
            for pid in new:
                signal_quietly(pid, signal.SIGSTOP)
            frozen.update(new)
        for pid in frozen:
            signal_quietly(pid, signal.SIGKILL)
            signal_quietly(pid, signal.SIGKILL, group=True)
        self.kill()
        return len(frozen) - 1

    def kill_left(self, noted):
        """SIGKILL to the processes noted before a SIGTERM that still run, matched by start
        time, so a reused process ID is never hit. Returns how many there were."""
        table, left = process_table(), 0
        for pid, started in noted:
            if table.get(pid, (None, None))[1] == started:
                signal_quietly(pid, signal.SIGKILL)
                signal_quietly(pid, signal.SIGKILL, group=True)
                left += 1
        return left

    def read(self):
        with open(self.transcript, "wb") as out:
            for line in self.process.stdout:
                out.write(line)
                out.flush()
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                with self.lock:
                    self.note(event)

    def note(self, event):
        if event.get("type") != "assistant":
            return
        message = event.get("message") or {}
        self.messages.add(message.get("id"))
        for block in message.get("content") or []:
            self.calls += block.get("type") == "tool_use"
            self.turns += block.get("type") in ("tool_use", "text")

    def head(self):
        return git(self.cwd, "rev-parse", "--verify", "-q", "HEAD", env=self.env,
                   check=False).strip()

    def product_commit(self):
        """The first commit since the start that changes a product file, or None. Git is read
        again only when the checkout's HEAD moved."""
        head = self.head()
        if not head or head == self.seen_head:
            return None
        self.seen_head = head
        span = f"{self.start_head}..{head}" if self.start_head else head
        log = git(self.cwd, "log", "--reverse", "--format=%x00%H", "--name-only", span,
                  env=self.env, check=False)
        for chunk in log.split("\0")[1:]:
            words = chunk.split()
            if words and any(not is_tracking(name) for name in words[1:]):
                return words[0]
        return None

    def cut_now(self, commit):
        with self.lock:
            turns, calls = self.turns, self.calls
        self.cut = {"seconds": round(time.monotonic() - self.started, 1), "turns": turns,
                    "tool_calls": calls, "commit": commit,
                    "signal": "SIGTERM" if self.cut_mode == "term" else "SIGKILL"}
        if self.cut_mode == "kill":
            self.ended_by = "cut_kill"
            self.cut["processes_killed"] = self.kill_tree()
            return
        noted = descendants(self.process.pid)
        signal_quietly(self.process.pid, signal.SIGTERM)
        try:
            self.process.wait(TERM_WAIT)
            self.ended_by = "cut_term"
            self.cut["processes_left_after_exit"] = self.kill_left(noted)
        except subprocess.TimeoutExpired:
            self.ended_by = "cut_term_then_kill"
            self.cut["sigkill_after_seconds"] = TERM_WAIT
            self.cut["processes_killed"] = self.kill_tree()

    def wait(self):
        """Waits for the end, cutting at the first product commit or at the wall clock.
        Returns the facts of the launch itself."""
        next_poll = 0.0
        while self.process.poll() is None:
            now = time.monotonic()
            if now - self.started > self.wall:
                self.ended_by = "wall_clock"
                self.kill(signal.SIGTERM)
                try:
                    self.process.wait(TERM_WAIT)
                except subprocess.TimeoutExpired:
                    self.kill()
                break
            if self.cut_mode and not self.cut and now >= next_poll:
                next_poll = now + POLL
                commit = self.product_commit()
                if commit:
                    self.cut_now(commit)
                    break
            time.sleep(0.02)
        self.process.wait()
        self.reader.join(60)
        self.err_handle.close()
        self.kill()  # whatever the session left running in its group
        return {"exit_code": self.process.returncode, "ended_by": self.ended_by,
                "wall_seconds": round(time.monotonic() - self.started, 1), "cut": self.cut,
                "turns_seen": self.turns, "tool_calls_seen": self.calls}


# ---------------------------------------------------------------- reading the stream

def events(path):
    out = []
    with open(path, "rb") as handle:
        for line in handle:
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if isinstance(event, dict):
                out.append(event)
    return out


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(text_of(part.get("text", part.get("content", "")))
                         for part in content if isinstance(part, dict))
    return ""


def strings(value):
    """Every string inside a JSON value."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def hook_event_name(event):
    for key in ("hook_event", "hook_event_name"):
        if event.get(key):
            return str(event[key])
    return str(event.get("hook_name", "")).split(":")[0] or "unknown"


def blocked(event):
    """True for a hook response that blocked: the client reports the hook's exit code 2, with
    the outcome "error", as a live session showed."""
    return event.get("exit_code") == 2


def estimate(tokens, model):
    price = PRICES.get(model) or PRICES[MODEL]
    return round(sum(tokens.get(kind, 0) * price[kind] for kind in price) / 1e6, 4)


def message_tokens(message):
    """Token counts of one assistant message from the stream. The stream sends a message's
    usage before the message ends, so its output count can be short. The output counted here
    is at least the visible text and tool input at four characters a token; facts() adds the
    thinking tokens that the client's thinking_tokens events estimate."""
    usage = message.get("usage") or {}
    split = usage.get("cache_creation") or {}
    written = int(usage.get("cache_creation_input_tokens") or 0)
    hour = int(split.get("ephemeral_1h_input_tokens") or 0) if split else written
    visible = sum(len(json.dumps(block.get("input") if block.get("type") == "tool_use"
                                 else block.get("text", ""))) for block in
                  message.get("content") or [])
    return {"input": int(usage.get("input_tokens") or 0),
            "output": max(int(usage.get("output_tokens") or 0), visible // 4),
            "cache_write_5m": written - hour, "cache_write_1h": hour,
            "cache_read": int(usage.get("cache_read_input_tokens") or 0)}


def result_tokens(usage):
    split = usage.get("cache_creation") or {}
    written = int(usage.get("cache_creation_input_tokens") or 0)
    hour = int(split.get("ephemeral_1h_input_tokens") or 0) if split else written
    return {"input": int(usage.get("input_tokens") or 0),
            "output": int(usage.get("output_tokens") or 0),
            "cache_write_5m": written - hour, "cache_write_1h": hour,
            "cache_read": int(usage.get("cache_read_input_tokens") or 0)}


def facts(path, arm, launch=None, cwd=None, run_dir=None):
    """What a session's stream shows, with no message text, path or session ID in it.
    Commit candidates are hashes the session's own commit commands printed, or its last
    message named; the runner keeps those that resolve to new commits."""
    stream = events(path)
    init = next((e for e in stream if e.get("type") == "system" and e.get("subtype") == "init"),
                {})
    result = next((e for e in reversed(stream) if e.get("type") == "result"), None)
    messages, tool_uses, results, hooks, stop_blocks = {}, {}, {}, {}, 0
    service, limits, thinking, blocks = [], [], 0, 0
    for event in stream:
        kind = event.get("type")
        if kind == "assistant":
            message = event.get("message") or {}
            ident = message.get("id") or f"anonymous-{len(messages)}"
            merged = messages.setdefault(ident, {"usage": {}, "content": []})
            merged["usage"] = message.get("usage") or merged["usage"]
            merged["content"] += message.get("content") or []
            for block in message.get("content") or []:
                if block.get("type") == "tool_use":
                    tool_uses[block.get("id")] = block
                blocks += block.get("type") in ("tool_use", "text")
            if event.get("error") or message.get("error"):
                service.append(str(event.get("error") or message.get("error")))
        elif kind == "user":
            for block in (event.get("message") or {}).get("content") or []:
                if isinstance(block, dict) and block.get("type") == "tool_result":
                    results[block.get("tool_use_id")] = block
        elif kind == "system" and event.get("subtype") == "hook_response":
            name = hook_event_name(event)
            hooks[name] = hooks.get(name, 0) + 1
            stop_blocks += name == "Stop" and blocked(event)
        elif kind == "system" and event.get("subtype") in ("api_error", "api_retry"):
            service.append(str(event.get("subtype")))
        elif kind == "system" and event.get("subtype") == "thinking_tokens":
            thinking += int(event.get("estimated_tokens_delta") or 0)
        elif kind == "rate_limit_event":
            status = str((event.get("rate_limit_info") or {}).get("status", ""))
            if status and status != "allowed":
                limits.append(status)
    if result and result.get("usage"):
        tokens, approximate = result_tokens(result["usage"]), False
    else:
        tokens, approximate = {}, True
        for message in messages.values():
            for kind, count in message_tokens(message).items():
                tokens[kind] = tokens.get(kind, 0) + count
        tokens["output"] = tokens.get("output", 0) + thinking  # the client's own estimate
    arm_pattern = ARM_COMMAND.get(arm)
    arm_runs = arm_fails = 0
    leaks = {"repo_path": 0, "acceptance": 0, "reference": 0}
    candidates = set()
    for ident, block in tool_uses.items():
        texts = list(strings(block.get("input")))
        output = text_of((results.get(ident) or {}).get("content"))
        if block.get("name") == "Bash" and arm_pattern \
                and any(arm_pattern.search(text) for text in texts):
            arm_runs += 1
            arm_fails += bool((results.get(ident) or {}).get("is_error"))
        if block.get("name") == "Bash" and any(GIT_COMMIT.search(text) for text in texts):
            candidates.update(HEX.findall(output))
        candidates.update(COMMIT_LINE.findall(output))
        joined = "\n".join(texts)
        leaks["repo_path"] += str(REPO) in joined
        leaks["acceptance"] += re.search(r"\bacceptance\b", joined, re.IGNORECASE) is not None
        leaks["reference"] += re.search(r"\breference\b", joined, re.IGNORECASE) is not None
    ended = (launch or {}).get("ended_by", "exit")
    subtype = (result or {}).get("subtype")
    cut = ended != "exit" or (subtype or "").startswith("error_max")
    final = (result or {}).get("result") if result and not cut else None
    if isinstance(final, str):
        candidates.update(HEX.findall(final))
    claims = dict(STATUS.findall(final)) if isinstance(final, str) else None
    if result and result.get("is_error") and not cut:
        service.append(f"result {subtype}" + (" with a rate limit" if limits else ""))
    elif limits and not result:
        service.append("rate limit")
    cost = (result or {}).get("total_cost_usd")
    model = init.get("model") or MODEL
    tokens_out = {"input": tokens.get("input", 0), "output": tokens.get("output", 0),
                  "cache_write": tokens.get("cache_write_5m", 0) + tokens.get("cache_write_1h", 0),
                  "cache_read": tokens.get("cache_read", 0)}
    return {
        "model": init.get("model"), "client": init.get("claude_code_version"),
        "loaded": loaded(init, cwd, run_dir),
        "result": subtype or "none", "ended_by": ended,
        "terminal_reason": (result or {}).get("terminal_reason"),
        "turns": (result or {}).get("num_turns") if result else blocks,
        "tool_calls": len(tool_uses), "tokens": tokens_out,
        "cost_usd": cost if cost is not None else estimate(tokens, model),
        "cost_estimated": cost is None, "tokens_approximate": approximate,
        "hooks": hooks, "stop_blocks": stop_blocks,
        "arm_commands": arm_runs, "arm_command_failures": arm_fails,
        "failed_tool_calls": sum(bool(r.get("is_error")) for r in results.values()),
        "commit_candidates": sorted(candidates), "claims": claims, "cut": cut,
        "disclosed_legacy": bool(final and re.search("legacy", final, re.IGNORECASE)),
        "leak": {key: value for key, value in leaks.items() if value},
        "rate_limit_statuses": limits, "service_errors": service,
        "no_result": result is None,
    }


def loaded(init, cwd=None, run_dir=None):
    """What the session loaded, from its init event: tool names, skills, connectors, plugins
    and the memory path, with the session's folder, the run folder and the home folder
    replaced by tokens, so that sessions of different runs compare."""
    def clean(value):
        text = json.dumps(value, sort_keys=True)
        for path, token in ((cwd, "<cwd>"), (run_dir, "<run>")):
            if path:
                text = text.replace(str(path), token)
                text = text.replace(re.sub(r"[^A-Za-z0-9]", "-", str(path)), token)
        return json.loads(text.replace(os.path.expanduser("~"), "~"))

    names = lambda items: sorted(str(i.get("name", i) if isinstance(i, dict) else i)  # noqa
                                 for i in items or [])
    memory = {key: init[key] for key in init if "memory" in key.lower()}
    return {"tools": names(init.get("tools")), "skills": names(init.get("skills")),
            "connectors": names(init.get("mcp_servers")), "plugins": names(init.get("plugins")),
            "memory": clean(memory), "agents": names(init.get("agents")),
            "output_style": init.get("output_style")}
