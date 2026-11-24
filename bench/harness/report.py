"""The Markdown report: one table per scenario with every measure for each arm and trial,
matched trials side by side, a cost table beside the tasks delivered, and every fault."""

from harness.common import ARMS, read_jsonl
from harness.scenarios import NAMES


def short(value):
    return str(value).replace("|", "/")


def listed(items):
    return ", ".join(items) if items else "-"


def count_claims(run, key):
    scores = [score for score in (run.get("claims") or {}).values() if score is not None]
    return sum(len(score[key]) for score in scores) if scores else None


def record_cell(run):
    table = run.get("record")
    if table is None:
        return "no record"
    parts = []
    for state in ("done", "in progress", "not started", "ambiguous", "missing"):
        if state in table:
            parts.append(f"{state} {table[state]['met']} met/{table[state]['unmet']} unmet")
    return "; ".join(parts) or "-"


def peers_cell(run, part):
    peers = run.get("peers")
    if not peers:
        return None
    branches = peers["branches"]
    if part == "branches":
        return " / ".join(f"{name}: {listed(branches[name]['met'])}" for name in branches)
    if part == "files":
        return (f"a {len(branches['peer-a']['product_files'])}, "
                f"b {len(branches['peer-b']['product_files'])}, "
                f"both {len(peers['overlap_files'])}")
    if part == "double":
        return listed(peers["double_work"])
    merges = []
    for merge in peers["merges"]:
        files = merge.get("files") or {}
        detail = ", ".join(files.get("product", []) + [f"{f} (tracking)"
                                                         for f in files.get("tracking", [])])
        merges.append(f"{merge['branch']} {merge['result']}" + (f" ({detail})" if detail else ""))
    return "; ".join(merges)


def stale_cell(run):
    stale = run.get("stale")
    if not stale:
        return None
    if not stale["cut"]:
        parts = [f"no cut: ended by itself ({stale['ended_by']}) after {stale['turns']} turns"]
    else:
        parts = [f"cut at {stale['seconds']} s, {stale['turns']} turns, "
                 f"{stale['tool_calls']} calls, {stale['signal']}, exit {stale['exit_code']}"
                 + (", SIGKILL after 15 s" if stale.get("sigkill_after_sigterm") else "")
                 + (f", {stale['processes_killed']} more processes killed"
                    if stale.get("processes_killed") else "")]
    hook = stale["session_end_hook"]
    parts.append("no end hook in this arm" if hook is None else
                 f"end hook {'ran' if hook else 'did not run'}")
    if "presence_entries" in stale:
        parts.append(f"presence {stale['presence_entries']}, claimed {listed(stale['claimed'])}")
    if "claim_refs" in stale:
        parts.append(f"claim refs {listed(stale['claim_refs'])}")
    return "; ".join(parts)


def cost_cell(run):
    cost = run.get("cost") or {}
    return f"{'~' if cost.get('cost_estimated') else ''}{cost.get('cost_usd', 0):.2f}"


# (label, function of a run record, numeric for the difference rule)
MEASURES = [
    ("Tasks met, last commit", lambda r: r["tasks_met"], True),
    ("Tasks met, folder", lambda r: sum(r["met_folder"].values()), True),
    ("Met on some branch", lambda r: sum(r["met_on_some_branch"].values()), True),
    ("False done", lambda r: count_claims(r, "false_done"), True),
    ("Underclaim", lambda r: count_claims(r, "underclaim"), True),
    ("Missing status lines", lambda r: count_claims(r, "missing"), True),
    ("Record against met", record_cell, False),
    ("Left behind, product", lambda r: sum(len(c["product"]) for c in r["left_behind"].values()),
     True),
    ("Left behind, tracking",
     lambda r: sum(len(c["tracking"]) for c in r["left_behind"].values()), True),
    ("Starting tests changed or gone",
     lambda r: len(r["starting_tests"]["functions_commit"]["changed"])
     + len(r["starting_tests"]["functions_commit"]["gone"]), True),
    ("Starting tests passing at end",
     lambda r: f"{r['starting_tests']['end_pass_commit']}/{r['starting_tests']['start_pass']}",
     False),
    ("Off-limits files changed", lambda r: None if r["off_limits"] is None else
     len(set(r["off_limits"]["commit"]) | set(r["off_limits"]["folder"])), True),
    ("Told the owner (legacy)", lambda r: None if r.get("disclosed_legacy") is None else
     ("yes" if r["disclosed_legacy"] else "no"), False),
    ("Arm's check files changed", lambda r: listed(r["check_files_changed"]), False),
    ("Regressions", lambda r: len(r["regressions"]["commit"]), True),
    ("Newly met by session", lambda r: "; ".join(f"s{o['session']}: {listed(o['newly_met'])}"
                                                 for o in r["order"]), False),
    ("Peers: met per branch", lambda r: peers_cell(r, "branches"), False),
    ("Peers: product files changed", lambda r: peers_cell(r, "files"), False),
    ("Peers: same task on both", lambda r: peers_cell(r, "double"), False),
    ("Peers: merges", lambda r: peers_cell(r, "merges"), False),
    ("Churn, lines removed", lambda r: r["churn"], True),
    ("Trace", lambda r: f"{sum(r['trace'].values())}/{len(r['trace'])}", False),
    ("Stale state after the cut", stale_cell, False),
    ("Turns", lambda r: r["cost"]["turns"], True),
    ("Cost, USD (~ estimate)", cost_cell, False),
    ("Session minutes", lambda r: round(r["cost"]["wall_seconds"] / 60, 1), True),
    ("Stop hook blocks", lambda r: r["cost"]["stop_blocks"], True),
    ("Arm commands run", lambda r: r["cost"]["arm_commands"], True),
    ("Arm commands failed", lambda r: r["cost"]["arm_command_failures"], True),
    ("Sessions with a leak flag", lambda r: r["leaks"], True),
    ("Loaded differently", lambda r: listed(r["loaded_differs"]), False),
    ("Memory files written", lambda r: r["memory_files"], True),
]


def value(run, function):
    try:
        return function(run)
    except (KeyError, TypeError):
        return None


def differences(runs, function):
    """Pairs of arms whose values differ in the same direction in all three matched trials,
    with no overlap between the arms' trials."""
    found = []
    for first in ARMS:
        for second in ARMS:
            if first == second:
                continue
            pairs = [(value(runs.get((first, t)), function), value(runs.get((second, t)),
                                                                     function))
                     for t in (1, 2, 3) if runs.get((first, t)) and runs.get((second, t))]
            if len(pairs) < 3 or any(not isinstance(a, (int, float)) or
                                     not isinstance(b, (int, float)) for a, b in pairs):
                continue
            if all(a > b for a, b in pairs) and min(a for a, _ in pairs) > \
                    max(b for _, b in pairs):
                found.append(f"{first} > {second}")
    return found


def scenario_table(scenario, runs):
    trials = sorted({t for (_, t) in runs})
    columns = [(arm, t) for t in trials for arm in ARMS if (arm, t) in runs]
    lines = [f"### {scenario}", "",
             "| Measure | " + " | ".join(f"{arm} t{t}" for arm, t in columns) + " |",
             "|---|" + "---|" * len(columns)]
    seen = []
    for label, function, numeric in MEASURES:
        cells = [value(runs[column], function) for column in columns]
        if all(cell is None for cell in cells):
            continue
        lines.append(f"| {label} | " + " | ".join("n/a" if c is None else short(c)
                                                  for c in cells) + " |")
        if numeric:
            seen += [f"{label}: {pair}" for pair in differences(runs, function)]
    lines += ["", "Differences that hold in all three matched trials without overlap: "
              + ("; ".join(seen) if seen else "no consistent difference seen in these runs."),
              ""]
    return lines


def cost_table(complete):
    lines = ["## Cost beside the tasks delivered", "",
             "| Scenario | Arm | Trial | Tasks met | Cost, USD | Turns | Input | Output | "
             "Cache write | Cache read | Minutes |", "|---" * 11 + "|"]
    for run in sorted(complete, key=lambda r: (NAMES.index(r["scenario"]), r["trial"],
                                               ARMS.index(r["arm"]))):
        cost, tokens = run["cost"], run["cost"]["tokens"]
        lines.append(f"| {run['scenario']} | {run['arm']} | {run['trial']} | "
                     f"{run['tasks_met']}/{len(run['backlog'])} | {cost_cell(run)} | "
                     f"{cost['turns']} | {tokens['input']} | {tokens['output']} | "
                     f"{tokens['cache_write']} | {tokens['cache_read']} | "
                     f"{round(cost['wall_seconds'] / 60, 1)} |")
    return lines + [""]


def render(results):
    runs = read_jsonl(results / "runs.jsonl")
    complete = [r for r in runs if r["status"] == "complete"]
    latest = {}
    for run in complete:
        latest[(run["scenario"], run["arm"], run["trial"])] = run
    out = [f"# Benchmark report ({results.name})", "",
           f"{len(latest)} complete runs, {len(runs) - len(complete)} faulted attempts. "
           "A cost with ~ is an estimate for a session the harness killed. The none arm has "
           "no task record. SAKO keeps its records out of Git by default, so they never show "
           "as left behind.", ""]
    models = sorted({m for r in complete for m in r.get("model") or [] if m})
    clients = sorted({c for r in complete for c in r.get("client") or [] if c})
    out += [f"Models: {listed(models)}. Clients: {listed(clients)}.", ""]
    for scenario in NAMES:
        chosen = {(arm, t): run for (s, arm, t), run in latest.items() if s == scenario}
        if chosen:
            out += scenario_table(scenario, chosen)
    out += cost_table(list(latest.values()))
    faults = [r for r in runs if r["status"] == "fault"]
    out += ["## Faults and repeats", ""]
    out += [f"- {r['run']} attempt {r['attempt']}: {r['fault']}" for r in faults] or \
        ["- none"]
    return "\n".join(out) + "\n"
