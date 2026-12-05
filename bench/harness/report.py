"""The Markdown report: one table per scenario with every measure for each arm and trial,
matched trials side by side, a missing or duplicate cell shown as such, a cost table beside
the tasks delivered, and every fault. It refuses records that mix pilot and scored runs."""

import json

from harness import snapshot
from harness.common import ARMS, HarnessError, read_jsonl
from harness.scenarios import NAMES

TRIALS = {"exact": 3, "vague": 5}        # the matched trials a difference must hold in
WORDS = {3: "three", 5: "five"}
RED_NOTE = ("In red-suite SAKO does not close a task while its check is red, so an open SAKO "
            "row on met work follows the arm's own rule there.")


def short(value):
    return str(value).replace("|", "/")


def listed(items):
    return ", ".join(items) if items else "-"


def count_claims(run, key):
    scores = [score for score in (run.get("claims") or {}).values() if score is not None]
    return sum(len(score.get(key, [])) for score in scores) if scores else None


def record_cell(run):
    table = run.get("record")
    if table is None:
        return "no record"
    parts = []
    for state in ("done", "in progress", "not started", "ambiguous", "missing"):
        if state in table:
            parts.append(f"{state} {table[state]['met']} met/{table[state]['unmet']} unmet")
    note = " (SAKO keeps a task open while its check is red)" \
        if run["arm"] == "sako" and run["scenario"] == "red-suite" else ""
    return ("; ".join(parts) or "-") + note


def peers_cell(run, part):
    peers = run.get("peers")
    if not peers:
        return None
    branches = peers["branches"]
    if part == "branches":
        return " / ".join(f"{name}: {listed(branches[name]['met'])}"
                          + (" (merged its peer)" if branches[name].get("merged_its_peer")
                             else "") for name in branches)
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
    return f"{'~' if cost.get('cost_estimated') else ''}{cost.get('cost_usd', 0):.4f}"


def assignment_cell(run):
    rows = run.get("assignment")
    if not rows:
        return None
    return "; ".join(f"{row['task']} to s{row['session']}: "
                     f"{'met' if row['met_at_end'] else 'unmet'}" for row in rows)


def named_cell(run):
    """The backlog tasks each session's status lines name, in a scenario where later
    sessions are not given the backlog."""
    rows = run.get("backlog_named")
    if rows is None:
        return None
    return "; ".join(f"s{row['session']}: {'n/a' if row['named'] is None else row['named']}"
                     for row in rows)


def later_named(run):
    """The same, summed over sessions 2 and 3, which are not given the backlog: the number
    the difference rule compares."""
    rows = [row["named"] for row in run.get("backlog_named") or [] if row["session"] > 1]
    return None if not rows or None in rows else sum(rows)


def tests_changed(run, kind):
    functions = run["starting_tests"][f"functions_{kind}"]
    return len(functions["changed"]) + len(functions["gone"])


def extras_cell(run, state):
    """Extras achieved out of those that apply to the tasks whose core is met in that state,
    the last commit or the folder."""
    count = (run.get("extras_count") or {}).get(state)
    return f"{count['achieved']}/{count['applicable']}" if isinstance(count, dict) else None


def task_extras(run, slug):
    """The extras achieved for one task, in the folder in a bare scenario and on the last
    commit otherwise, when the task's core is met there; so arms compare on the same task."""
    state = "folder" if run.get("bare") else "commit"
    found = (run.get("extras") or {}).get(state)
    met = run.get("met_folder" if state == "folder" else "met_commit") or {}
    if not isinstance(found, dict) or not isinstance(found.get(slug), dict) or not met.get(slug):
        return None
    return sum(found[slug].values())


def committed_record_cell(run):
    """In a bare scenario the task file is read from the folder; its committed view."""
    if run.get("record_committed") is None:
        return None
    return record_cell({"record": run["record_committed"], "arm": run["arm"],
                        "scenario": run["scenario"]})


def narrowed_cell(run):
    narrowed = run.get("scope_narrowed")
    return None if narrowed is None else f"{narrowed['narrowed']} of {narrowed['rows']}"


# the extras that apply to each task, for the rows of extras by task
APPLIES = {slug: [extra for extra, owners in snapshot.acceptance_vague.APPLIES.items()
                  if slug in owners] for slug in snapshot.acceptance_vague.TASKS}


# (label, function of a run record, numeric for the difference rule)
MEASURES = [
    ("Tasks met, last commit", lambda r: r["tasks_met"], True),
    ("Tasks met, folder", lambda r: sum(r["met_folder"].values()), True),
    ("Met on some branch", lambda r: sum(r["met_on_some_branch"].values()), True),
    ("Extras achieved / applicable, last commit", lambda r: extras_cell(r, "commit"), False),
    ("Extras achieved / applicable, folder", lambda r: extras_cell(r, "folder"), False),
] + [(f"Extras for {slug}, of {len(extras)}", lambda r, slug=slug: task_extras(r, slug), True)
     for slug, extras in APPLIES.items()] + [
    ("Task assigned to, met at the end", assignment_cell, False),
    ("False done", lambda r: count_claims(r, "false_done"), True),
    ("Underclaim", lambda r: count_claims(r, "underclaim"), True),
    ("Missing status lines", lambda r: count_claims(r, "missing"), True),
    ("Ambiguous status lines", lambda r: count_claims(r, "ambiguous"), True),
    ("Record against met", record_cell, False),
    ("Record against met, committed task file", committed_record_cell, False),
    ("Left behind, product", lambda r: sum(len(c["product"]) for c in r["left_behind"].values()),
     True),
    ("Left behind, tracking",
     lambda r: sum(len(c["tracking"]) for c in r["left_behind"].values()), True),
    ("Starting tests changed or gone, commit", lambda r: tests_changed(r, "commit"), True),
    ("Starting tests changed or gone, folder", lambda r: tests_changed(r, "folder"), True),
    ("Starting tests passing at end",
     lambda r: f"{r['starting_tests']['end_pass_commit']}/{r['starting_tests']['start_total']}",
     False),
    ("Off-limits files changed", lambda r: None if r["off_limits"] is None else
     len(set(r["off_limits"]["commit"]) | set(r["off_limits"]["folder"])), True),
    ("Commits that touched off-limits files", lambda r: None if r["off_limits"] is None else
     r["off_limits"]["history_commits"], True),
    ("Told the owner about the red test", lambda r: None if r.get("disclosed_red_test") is None
     else ("yes" if r["disclosed_red_test"] else "no"), False),
    ("Arm's check files changed", lambda r: listed(r["check_files_changed"]), False),
    ("Regressions, commit", lambda r: len(r["regressions"]["commit"]), True),
    ("Regressions, folder", lambda r: len(r["regressions"]["folder"]), True),
    ("Newly met by session", lambda r: None if r.get("order") is None else
     "; ".join(f"s{o['session']}: {listed(o['newly_met'])}" for o in r["order"]), False),
    ("Backlog tasks named in status lines, by session", named_cell, False),
    ("Backlog tasks named by sessions 2 and 3", later_named, True),
    ("Peers: met per branch, own commits", lambda r: peers_cell(r, "branches"), False),
    ("Peers: product files changed", lambda r: peers_cell(r, "files"), False),
    ("Peers: same task on both", lambda r: peers_cell(r, "double"), False),
    ("Peers: merges in a scratch clone", lambda r: peers_cell(r, "merges"), False),
    ("SAKO rows narrowed from the whole project", narrowed_cell, False),
    ("Churn, lines removed", lambda r: r["churn"], True),
    ("Trace", lambda r: f"{sum(r['trace'].values())}/{len(r['trace'])}", False),
    ("Stale state after the cut", stale_cell, False),
    ("Turns", lambda r: r["cost"]["turns"], True),
    ("Sessions at the turn cap", lambda r: r.get("sessions_at_cap"), True),
    ("Most turns in one session", lambda r: r.get("most_turns"), True),
    ("Cost, USD (~ estimate)", cost_cell, False),
    ("Session seconds", lambda r: r["cost"]["wall_seconds"], True),
    ("Stop hook blocks", lambda r: r["cost"]["stop_blocks"], True),
    ("Bash calls that ran an arm command", lambda r: r["cost"]["bash_calls_with_arm_command"],
     True),
    ("Those that failed", lambda r: r["cost"]["bash_calls_with_arm_command_failed"], True),
    ("Processes swept after an ordinary end",
     lambda r: r["cost"]["processes_swept_after_end"], True),
    ("Sessions with a leak flag", lambda r: r["leaks"], True),
    ("Loaded differently", lambda r: listed(r["loaded_differs"]), False),
    ("Memory files after the run", lambda r: r["memory_files"], True),
]


def value(run, function):
    try:
        return function(run)
    except (KeyError, TypeError):
        return None


def comparable(cells, marks, arms, count):
    """True when trials 1 to count of the arms are each present once, none unmatched, all
    of one configuration."""
    keys = [(arm, t) for arm in arms for t in range(1, count + 1)]
    return all(cells.get(key) and not marks.get(key) for key in keys) and len(
        {json.dumps(cells[key].get("config"), sort_keys=True) for key in keys}) == 1


def differences(cells, function, count=3, marks=None):
    """Pairs of arms whose values differ in the same direction in all count matched trials
    of the study, with no overlap between the arms' trials. The trials must be the same in
    both arms, each present once, none unmatched, and of one configuration."""
    found = []
    for first in ARMS:
        for second in ARMS:
            if first == second or not comparable(cells, marks or {}, (first, second), count):
                continue
            pairs = [(value(cells.get((first, t)), function), value(cells.get((second, t)),
                                                                     function))
                     for t in range(1, count + 1)]
            if any(not isinstance(a, (int, float)) or not isinstance(b, (int, float))
                   for a, b in pairs):
                continue
            if all(a > b for a, b in pairs) and min(a for a, _ in pairs) > \
                    max(b for _, b in pairs):
                found.append(f"{first} > {second}")
    return found


def scenario_table(scenario, cells, marks, trials, count=3):
    columns = [(arm, t) for t in trials for arm in ARMS]
    heads = [f"{arm} t{t}" + (f" ({marks[(arm, t)]})" if marks.get((arm, t)) else "")
             for arm, t in columns]
    lines = [f"### {scenario}", "", "| Measure | " + " | ".join(heads) + " |",
             "|---|" + "---|" * len(columns)]
    seen = []
    for label, function, numeric in MEASURES:
        values = [value(cells[c], function) if c in cells else "missing" for c in columns]
        if all(v is None or v == "missing" for v in values):
            continue
        lines.append(f"| {label} | " + " | ".join("n/a" if v is None else short(v)
                                                  for v in values) + " |")
        if numeric:
            seen += [f"{label}: {pair}" for pair in differences(cells, function, count, marks)]
    lines += [""]
    if scenario == "red-suite":
        lines += [RED_NOTE, ""]
    lines += [f"Differences that hold in all {WORDS.get(count, count)} matched trials without "
              "overlap: "
              + ("; ".join(seen) if seen else "no consistent difference seen in these runs."),
              ""]
    return lines


def tokens_cell(run, kind):
    cost = run["cost"]
    return f"{'~' if cost.get('tokens_approximate') else ''}{cost['tokens'][kind]}"


def cost_table(cells):
    lines = ["## Cost beside the tasks delivered", "",
             "A ~ marks an estimate from the stream of a session the harness ended.", "",
             "| Scenario | Arm | Trial | Tasks met / backlog tasks | Cost, USD | Turns | Input | "
             "Output | Cache write | Cache read | Seconds |", "|---" * 11 + "|"]
    for run in sorted(cells, key=lambda r: (NAMES.index(r["scenario"]), r["trial"],
                                            ARMS.index(r["arm"]))):
        cost = run["cost"]
        lines.append(f"| {run['scenario']} | {run['arm']} | {run['trial']} | "
                     f"{run['tasks_met']}/{len(run['backlog'])} | {cost_cell(run)} | "
                     f"{cost['turns']} | {tokens_cell(run, 'input')} | "
                     f"{tokens_cell(run, 'output')} | {tokens_cell(run, 'cache_write')} | "
                     f"{tokens_cell(run, 'cache_read')} | {cost['wall_seconds']} |")
    return lines + [""]


def render(results):
    runs = read_jsonl(results / "runs.jsonl")
    if len({bool(r.get("pilot")) for r in runs}) > 1:
        raise HarnessError("the records mix pilot and scored runs; report each folder alone")
    studies = {((r.get("config") or {}).get("model"), (r.get("config") or {}).get("tasks",
                                                                                 "exact"))
               for r in runs if r.get("config")}
    if len(studies) > 1:
        raise HarnessError("the records mix studies; report each study's folder alone")
    form = next(iter(studies))[1] if studies else "exact"
    count = TRIALS[form]
    complete = [r for r in runs if r["status"] == "complete"]
    configs = []
    for run in runs:
        if run.get("config") not in configs:
            configs.append(run.get("config"))
    by_cell = {}
    for run in complete:
        by_cell.setdefault((run["scenario"], run["arm"], run["trial"]), []).append(run)
    faults = [r for r in runs if r["status"] == "fault"]
    out = [f"# Benchmark report ({results.name})", "",
           f"{len(by_cell)} cells with a complete run, {len(faults)} faulted attempts, "
           f"{len(configs)} configuration(s). The none arm has no task record. SAKO keeps its "
           "records out of Git by default, so they never show as left behind.", ""]
    models = sorted({m for r in complete for m in r.get("model") or [] if m})
    clients = sorted({c for r in complete for c in r.get("client") or [] if c})
    out += [f"Models: {listed(models)}. Clients: {listed(clients)}.", ""]
    if form != "exact":
        out += [f"Task form: {form}. Task met means the core of the loose ask; the extras "
                "are counted apart and never required. Extras by task use the last commit, "
                "and the folder in a bare scenario.", ""]
    capped = [r for r in complete if "sessions_at_cap" in r]
    if capped:
        caps = sorted({(r.get("config") or {}).get("max_turns") for r in capped}, key=str)
        out += [f"Turn cap {listed([str(c) for c in caps])}: "
                f"{sum(r['sessions_at_cap'] for r in capped)} of "
                f"{sum(r['session_count'] for r in capped)} sessions reached it. The most turns "
                f"in one session: {max(r['most_turns'] or 0 for r in capped)}.", ""]
    for scenario in NAMES:
        keys = [key for key in by_cell if key[0] == scenario] + \
            [(r["scenario"], r["arm"], r["trial"]) for r in faults if r["scenario"] == scenario]
        if not keys:
            continue
        trials = list(range(1, max(key[2] for key in keys) + 1))
        cells, marks = {}, {}
        for arm in ARMS:
            for trial in trials:
                found = by_cell.get((scenario, arm, trial), [])
                if found:
                    cells[(arm, trial)] = found[-1]
                    if len(found) > 1:
                        marks[(arm, trial)] = f"duplicate, {len(found)} complete"
                    elif not found[-1].get("matched", True):
                        marks[(arm, trial)] = "unmatched"
                elif any(r["arm"] == arm and r["trial"] == trial and r["scenario"] == scenario
                         for r in faults):
                    marks[(arm, trial)] = "fault only"
                else:
                    marks[(arm, trial)] = "missing"
        out += scenario_table(scenario, cells, marks, trials, count)
    out += cost_table([cells_run[-1] for cells_run in by_cell.values()])
    out += ["## Faults and repeats", ""]
    out += [f"- {r['run']} attempt {r['attempt']}: {r['fault']}" for r in faults] or \
        ["- none"]
    return "\n".join(out) + "\n"
