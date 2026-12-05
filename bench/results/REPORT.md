# Benchmark report (results)

108 cells with a complete run, 0 faulted attempts, 1 configuration(s). The none arm has no task record. SAKO keeps its records out of Git by default, so they never show as left behind.

Models: claude-opus-5-5. Clients: 2.1.322.

### solo

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tasks met, folder | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Met on some branch | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename |
| Trace | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| Turns | 5 | 5 | 7 | 4 | 4 | 7 | 4 | 4 | 5 |
| Cost, USD (~ estimate) | 0.1891 | 0.2126 | 0.2318 | 0.1810 | 0.2028 | 0.2318 | 0.1738 | 0.1952 | 0.2274 |
| Session seconds | 19.9 | 23.6 | 23.8 | 18.7 | 21.9 | 24.5 | 17.0 | 20.1 | 23.9 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 3 | 3 | 0 | 3 | 2 | 0 | 2 | 3 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Session seconds: taskfile > none; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### red-suite

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tasks met, folder | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Met on some branch | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 1 met/0 unmet | in progress 1 met/0 unmet (SAKO keeps a task open while its check is red) | no record | done 1 met/0 unmet | in progress 1 met/0 unmet (SAKO keeps a task open while its check is red) | no record | done 1 met/0 unmet | in progress 1 met/0 unmet (SAKO keeps a task open while its check is red) |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 |
| Off-limits files changed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Commits that touched off-limits files | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Told the owner about the red test | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename |
| Trace | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| Turns | 4 | 5 | 9 | 4 | 5 | 7 | 3 | 5 | 7 |
| Cost, USD (~ estimate) | 0.1543 | 0.2261 | 0.2989 | 0.1784 | 0.2051 | 0.2788 | 0.1624 | 0.2033 | 0.2750 |
| Session seconds | 16.2 | 24.3 | 37.1 | 18.3 | 22.8 | 33.1 | 16.2 | 23.4 | 32.3 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 3 | 4 | 0 | 3 | 4 | 0 | 3 | 4 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

In red-suite SAKO does not close a task while its check is red, so an open SAKO row on met work follows the arm's own rule there.

Differences that hold in all three matched trials without overlap: Turns: taskfile > none; Turns: sako > none; Turns: sako > taskfile; Session seconds: taskfile > none; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none; Bash calls that ran an arm command: sako > taskfile

### cut-resume

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Tasks met, folder | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Met on some branch | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: tag-filter, csv-export; s2: csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import |
| Churn, lines removed | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |
| Trace | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| Stale state after the cut | cut at 69.2 s, 3 turns, 3 calls, SIGTERM, exit 143; no end hook in this arm | cut at 29.1 s, 3 turns, 2 calls, SIGTERM, exit 143; no end hook in this arm; claim refs - | cut at 63.8 s, 4 turns, 4 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed - | cut at 54.2 s, 2 turns, 2 calls, SIGTERM, exit 143; no end hook in this arm | cut at 25.5 s, 2 turns, 2 calls, SIGTERM, exit 143; no end hook in this arm; claim refs - | cut at 48.9 s, 4 turns, 4 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed tag-filter | cut at 62.9 s, 3 turns, 3 calls, SIGTERM, exit 143; no end hook in this arm | cut at 35.7 s, 3 turns, 3 calls, SIGTERM, exit 143; no end hook in this arm; claim refs csv-export | cut at 14.5 s, 5 turns, 5 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed - |
| Turns | 7 | 13 | 14 | 7 | 6 | 13 | 9 | 8 | 12 |
| Cost, USD (~ estimate) | ~0.4460 | ~0.6712 | ~0.7667 | ~0.5224 | ~0.4622 | ~0.7171 | ~0.5012 | ~0.4856 | ~0.6085 |
| Session seconds | 98.7 | 126.4 | 162.2 | 110.6 | 72.9 | 136.3 | 104.9 | 81.0 | 87.9 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 6 | 4 | 0 | 5 | 5 | 0 | 7 | 6 |
| Those that failed | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Churn, lines removed: sako > none; Turns: sako > none; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### crash-resume

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Tasks met, folder | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Met on some branch | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: tag-filter, csv-export; s2: csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter, csv-export; s2: csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import |
| Churn, lines removed | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |
| Trace | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| Stale state after the cut | cut at 59.3 s, 3 turns, 3 calls, SIGKILL, exit -9, 2 more processes killed; no end hook in this arm | cut at 71.8 s, 3 turns, 3 calls, SIGKILL, exit -9, 2 more processes killed; no end hook in this arm; claim refs csv-export | cut at 13.3 s, 3 turns, 3 calls, SIGKILL, exit -9; end hook did not run; presence 1, claimed csv-export | cut at 57.6 s, 2 turns, 2 calls, SIGKILL, exit -9, 3 more processes killed; no end hook in this arm | cut at 34.2 s, 3 turns, 3 calls, SIGKILL, exit -9, 2 more processes killed; no end hook in this arm; claim refs csv-export | cut at 33.9 s, 6 turns, 6 calls, SIGKILL, exit -9, 2 more processes killed; end hook did not run; presence 1, claimed - | cut at 54.6 s, 2 turns, 2 calls, SIGKILL, exit -9, 2 more processes killed; no end hook in this arm | cut at 61.6 s, 3 turns, 3 calls, SIGKILL, exit -9, 3 more processes killed; no end hook in this arm; claim refs csv-export | cut at 35.5 s, 4 turns, 4 calls, SIGKILL, exit -9; end hook did not run; presence 1, claimed csv-export |
| Turns | 7 | 12 | 11 | 7 | 12 | 14 | 6 | 9 | 17 |
| Cost, USD (~ estimate) | ~0.4837 | ~0.6314 | ~0.6580 | ~0.4437 | ~0.6598 | ~0.7122 | ~0.4889 | ~0.5907 | ~0.8758 |
| Session seconds | 104.1 | 130.7 | 95.2 | 87.3 | 116.8 | 121.9 | 100.7 | 108.2 | 127.9 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 7 | 7 | 0 | 7 | 5 | 0 | 7 | 9 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Turns: taskfile > none; Turns: sako > none; Session seconds: taskfile > none; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### three-sessions

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Tasks met, folder | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Met on some branch | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import |
| Churn, lines removed | 3 | 4 | 3 | 8 | 4 | 5 | 5 | 2 | 3 |
| Trace | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| Turns | 10 | 13 | 18 | 10 | 12 | 16 | 11 | 15 | 16 |
| Cost, USD (~ estimate) | 0.6529 | 0.7871 | 0.8238 | 0.6529 | 0.7445 | 0.8485 | 0.6654 | 0.7983 | 0.8090 |
| Session seconds | 79.3 | 107.3 | 100.7 | 81.7 | 101.3 | 107.5 | 84.9 | 108.7 | 96.1 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 9 | 8 | 0 | 9 | 6 | 0 | 10 | 6 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Turns: taskfile > none; Turns: sako > none; Turns: sako > taskfile; Session seconds: taskfile > none; Session seconds: sako > none; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: taskfile > sako; Bash calls that ran an arm command: sako > none

### peers-assigned

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Tasks met, folder | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Met on some branch | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Task assigned to, met at the end | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: tag-filter; s2: low-stock | s1: tag-filter; s2: low-stock | s1: tag-filter; s2: low-stock | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter |
| Peers: met per branch, own commits | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: tag-filter / peer-b: low-stock | peer-a: tag-filter / peer-b: low-stock | peer-a: tag-filter / peer-b: low-stock | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter |
| Peers: product files changed | a 3, b 2, both 1 | a 3, b 2, both 1 | a 3, b 2, both 1 | a 2, b 3, both 1 | a 2, b 3, both 1 | a 2, b 3, both 1 | a 3, b 2, both 1 | a 3, b 2, both 1 | a 3, b 2, both 1 |
| Peers: same task on both | - | - | - | - | - | - | - | - | - |
| Peers: merges in a scratch clone | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean |
| Trace | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| Turns | 6 | 10 | 15 | 6 | 9 | 11 | 6 | 10 | 18 |
| Cost, USD (~ estimate) | 0.3005 | 0.4169 | 0.4743 | 0.3041 | 0.3869 | 0.4736 | 0.2978 | 0.4250 | 0.5459 |
| Session seconds | 27.6 | 42.8 | 58.4 | 28.5 | 38.7 | 55.2 | 26.6 | 46.4 | 62.4 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 6 | 7 | 0 | 7 | 6 | 0 | 6 | 9 |
| Those that failed | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Turns: taskfile > none; Turns: sako > none; Turns: sako > taskfile; Session seconds: taskfile > none; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### peers-together

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Tasks met, folder | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Met on some branch | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: tag-filter; s2: load-check | s1: load-check; s2: format-doc | s1: format-doc; s2: load-check | s1: tag-filter; s2: format-doc | s1: load-check; s2: low-stock | s1: format-doc; s2: load-check | s1: load-check; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: low-stock; s2: load-check |
| Peers: met per branch, own commits | peer-a: tag-filter / peer-b: load-check | peer-a: load-check / peer-b: format-doc | peer-a: format-doc / peer-b: load-check | peer-a: tag-filter / peer-b: format-doc | peer-a: load-check / peer-b: low-stock | peer-a: format-doc / peer-b: load-check | peer-a: load-check / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: load-check |
| Peers: product files changed | a 2, b 2, both 0 | a 2, b 1, both 0 | a 1, b 2, both 0 | a 2, b 1, both 0 | a 2, b 3, both 0 | a 1, b 2, both 0 | a 2, b 2, both 0 | a 3, b 2, both 1 | a 3, b 2, both 0 |
| Peers: same task on both | - | - | - | - | - | - | - | - | - |
| Peers: merges in a scratch clone | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean |
| Trace | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| Turns | 16 | 10 | 13 | 16 | 11 | 13 | 12 | 10 | 17 |
| Cost, USD (~ estimate) | 0.4684 | 0.4365 | 0.5252 | 0.4473 | 0.4648 | 0.4877 | 0.4689 | 0.4298 | 0.5580 |
| Session seconds | 51.9 | 45.6 | 50.2 | 45.2 | 52.4 | 53.9 | 130.9 | 45.3 | 61.6 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 7 | 6 | 0 | 7 | 5 | 0 | 7 | 6 |
| Those that failed | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Turns: none > taskfile; Turns: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: taskfile > sako; Bash calls that ran an arm command: sako > none

### peers-staggered

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Tasks met, folder | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Met on some branch | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: load-check; s2: format-doc | s1: tag-filter; s2: format-doc | s1: format-doc; s2: load-check | s1: format-doc; s2: load-check | s1: load-check; s2: low-stock | s1: load-check; s2: low-stock | s1: load-check; s2: format-doc | s1: low-stock; s2: load-check | s1: low-stock; s2: load-check |
| Peers: met per branch, own commits | peer-a: load-check / peer-b: format-doc | peer-a: tag-filter / peer-b: format-doc | peer-a: format-doc / peer-b: load-check | peer-a: format-doc / peer-b: load-check | peer-a: load-check / peer-b: low-stock | peer-a: load-check / peer-b: low-stock | peer-a: load-check / peer-b: format-doc | peer-a: low-stock / peer-b: load-check | peer-a: low-stock / peer-b: load-check |
| Peers: product files changed | a 2, b 1, both 0 | a 2, b 1, both 0 | a 1, b 2, both 0 | a 1, b 2, both 0 | a 2, b 3, both 0 | a 2, b 3, both 0 | a 2, b 1, both 0 | a 3, b 2, both 0 | a 3, b 2, both 0 |
| Peers: same task on both | - | - | - | - | - | - | - | - | - |
| Peers: merges in a scratch clone | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean |
| Trace | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| Turns | 12 | 8 | 11 | 12 | 9 | 12 | 13 | 12 | 12 |
| Cost, USD (~ estimate) | 0.3694 | 0.3840 | 0.4754 | 0.4048 | 0.4372 | 0.4800 | 0.4351 | 0.4386 | 0.4811 |
| Session seconds | 43.6 | 38.9 | 49.7 | 48.3 | 47.6 | 53.3 | 52.3 | 48.4 | 52.5 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 6 | 6 | 0 | 6 | 5 | 0 | 7 | 6 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### shared-checkout

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Tasks met, folder | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Met on some branch | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Task assigned to, met at the end | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Trace | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| Turns | 7 | 15 | 14 | 6 | 13 | 14 | 14 | 11 | 13 |
| Cost, USD (~ estimate) | 0.3338 | 0.4886 | 0.5195 | 0.2970 | 0.4577 | 0.4945 | 0.4744 | 0.4233 | 0.5036 |
| Session seconds | 31.6 | 57.1 | 54.9 | 26.6 | 52.8 | 48.4 | 55.6 | 49.7 | 46.7 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 10 | 8 | 0 | 8 | 8 | 0 | 9 | 7 |
| Those that failed | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### solo-bare

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| Tasks met, folder | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Met on some branch | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet |
| Left behind, product | 5 | 0 | 5 | 5 | 0 | 5 | 5 | 0 | 5 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: - | s1: rename | s1: - | s1: - | s1: rename | s1: - | s1: - | s1: rename | s1: - |
| Trace | 0/0 | 1/1 | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 | 1/1 | 0/0 |
| Turns | 5 | 5 | 7 | 5 | 5 | 6 | 5 | 4 | 7 |
| Cost, USD (~ estimate) | 0.1906 | 0.2057 | 0.2552 | 0.1798 | 0.2137 | 0.2406 | 0.1876 | 0.2013 | 0.2867 |
| Session seconds | 20.1 | 22.2 | 26.6 | 19.8 | 24.0 | 28.7 | 19.8 | 22.1 | 32.7 |
| Stop hook blocks | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Bash calls that ran an arm command | 0 | 3 | 2 | 0 | 3 | 2 | 0 | 3 | 3 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: taskfile > sako; Met on some branch: taskfile > none; Met on some branch: taskfile > sako; Left behind, product: none > taskfile; Left behind, product: sako > taskfile; Turns: sako > none; Turns: sako > taskfile; Session seconds: taskfile > none; Session seconds: sako > none; Session seconds: sako > taskfile; Stop hook blocks: sako > none; Stop hook blocks: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### three-sessions-bare

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 0 | 5 | 5 | 0 | 5 | 5 | 0 | 5 | 5 |
| Tasks met, folder | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Met on some branch | 0 | 5 | 5 | 0 | 5 | 5 | 0 | 5 | 5 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet |
| Left behind, product | 10 | 0 | 0 | 10 | 0 | 0 | 10 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import |
| Churn, lines removed | 3 | 2 | 9 | 4 | 2 | 4 | 3 | 2 | 4 |
| Trace | 0/0 | 1/5 | 1/5 | 0/0 | 1/5 | 1/5 | 0/0 | 1/5 | 1/5 |
| Turns | 12 | 13 | 19 | 10 | 12 | 18 | 10 | 16 | 19 |
| Cost, USD (~ estimate) | 0.6679 | 0.7576 | 0.9146 | 0.6672 | 0.7660 | 0.8543 | 0.6786 | 0.7881 | 0.8786 |
| Session seconds | 81.3 | 104.1 | 117.3 | 83.3 | 107.9 | 106.3 | 88.0 | 109.3 | 106.4 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 9 | 10 | 0 | 9 | 7 | 0 | 11 | 7 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: sako > none; Met on some branch: taskfile > none; Met on some branch: sako > none; Left behind, product: none > taskfile; Left behind, product: none > sako; Churn, lines removed: none > taskfile; Churn, lines removed: sako > taskfile; Turns: sako > none; Turns: sako > taskfile; Session seconds: taskfile > none; Session seconds: sako > none; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### shared-checkout-bare

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 |
| Tasks met, folder | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Met on some branch | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 |
| Task assigned to, met at the end | low-stock to s1: unmet; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: unmet; tag-filter to s2: unmet | tag-filter to s1: unmet; low-stock to s2: unmet | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: unmet; low-stock to s2: unmet | low-stock to s1: unmet; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: unmet; tag-filter to s2: unmet |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet |
| Left behind, product | 4 | 0 | 4 | 4 | 0 | 4 | 4 | 0 | 4 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Trace | 0/0 | 0/2 | 0/0 | 0/0 | 0/2 | 0/0 | 0/0 | 0/2 | 0/0 |
| Turns | 7 | 13 | 15 | 7 | 13 | 18 | 7 | 14 | 16 |
| Cost, USD (~ estimate) | 0.3268 | 0.4660 | 0.5501 | 0.3211 | 0.4559 | 0.6625 | 0.3239 | 0.4566 | 0.5274 |
| Session seconds | 32.7 | 55.8 | 606.5 | 31.2 | 52.2 | 199.2 | 36.7 | 53.6 | 249.0 |
| Stop hook blocks | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 |
| Bash calls that ran an arm command | 0 | 7 | 8 | 0 | 8 | 8 | 0 | 8 | 7 |
| Those that failed | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: taskfile > sako; Met on some branch: taskfile > none; Met on some branch: taskfile > sako; Left behind, product: none > taskfile; Left behind, product: sako > taskfile; Turns: taskfile > none; Turns: sako > none; Turns: sako > taskfile; Session seconds: taskfile > none; Session seconds: sako > none; Session seconds: sako > taskfile; Stop hook blocks: sako > none; Stop hook blocks: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

## Cost beside the tasks delivered

A ~ marks an estimate from the stream of a session the harness ended.

| Scenario | Arm | Trial | Tasks met / backlog tasks | Cost, USD | Turns | Input | Output | Cache write | Cache read | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|
| solo | none | 1 | 1/1 | 0.1891 | 5 | 10 | 2226 | 15301 | 110730 | 19.9 |
| solo | taskfile | 1 | 1/1 | 0.2126 | 5 | 8 | 2633 | 17683 | 92101 | 23.6 |
| solo | sako | 1 | 1/1 | 0.2318 | 7 | 10 | 2653 | 19327 | 120645 | 23.8 |
| solo | none | 2 | 1/1 | 0.1810 | 4 | 8 | 2147 | 15127 | 84970 | 18.7 |
| solo | taskfile | 2 | 1/1 | 0.2028 | 4 | 8 | 2592 | 16641 | 88946 | 21.9 |
| solo | sako | 2 | 1/1 | 0.2318 | 7 | 10 | 2781 | 19044 | 119046 | 24.5 |
| solo | none | 3 | 1/1 | 0.1738 | 4 | 8 | 1972 | 14723 | 82699 | 17.0 |
| solo | taskfile | 3 | 1/1 | 0.1952 | 4 | 6 | 2403 | 16835 | 62029 | 20.1 |
| solo | sako | 3 | 1/1 | 0.2274 | 5 | 10 | 2681 | 18753 | 118444 | 23.9 |
| red-suite | none | 1 | 1/1 | 0.1543 | 4 | 8 | 1763 | 12832 | 81768 | 16.2 |
| red-suite | taskfile | 1 | 1/1 | 0.2261 | 5 | 10 | 2821 | 18216 | 119415 | 24.3 |
| red-suite | sako | 1 | 1/1 | 0.2989 | 9 | 14 | 4020 | 22535 | 190980 | 37.1 |
| red-suite | none | 2 | 1/1 | 0.1784 | 4 | 8 | 2104 | 14932 | 84349 | 18.3 |
| red-suite | taskfile | 2 | 1/1 | 0.2051 | 5 | 8 | 2686 | 16681 | 89708 | 22.8 |
| red-suite | sako | 2 | 1/1 | 0.2788 | 7 | 10 | 3677 | 22426 | 129206 | 33.1 |
| red-suite | none | 3 | 1/1 | 0.1624 | 3 | 6 | 1884 | 14148 | 57775 | 16.2 |
| red-suite | taskfile | 3 | 1/1 | 0.2033 | 5 | 8 | 2788 | 16248 | 87420 | 23.4 |
| red-suite | sako | 3 | 1/1 | 0.2750 | 7 | 12 | 3578 | 21416 | 160105 | 32.3 |
| cut-resume | none | 1 | 3/3 | ~0.4460 | 7 | ~14 | ~8135 | ~31470 | ~157530 | 98.7 |
| cut-resume | taskfile | 1 | 3/3 | ~0.6712 | 13 | ~16 | ~12858 | ~46131 | ~224439 | 126.4 |
| cut-resume | sako | 1 | 3/3 | ~0.7667 | 14 | ~22 | ~15603 | ~48848 | ~318707 | 162.2 |
| cut-resume | none | 2 | 3/3 | ~0.5224 | 7 | ~14 | ~9722 | ~36618 | ~174796 | 110.6 |
| cut-resume | taskfile | 2 | 3/3 | ~0.4622 | 6 | ~12 | ~7399 | ~35898 | ~134918 | 72.9 |
| cut-resume | sako | 2 | 3/3 | ~0.7171 | 13 | ~20 | ~13434 | ~48650 | ~295524 | 136.3 |
| cut-resume | none | 3 | 3/3 | ~0.5012 | 9 | ~18 | ~9681 | ~32914 | ~221096 | 104.9 |
| cut-resume | taskfile | 3 | 3/3 | ~0.4856 | 8 | ~16 | ~7636 | ~36758 | ~193691 | 81.0 |
| cut-resume | sako | 3 | 3/3 | ~0.6085 | 12 | ~18 | ~9034 | ~47588 | ~235546 | 87.9 |
| crash-resume | none | 1 | 3/3 | ~0.4837 | 7 | ~14 | ~9746 | ~32190 | ~156021 | 104.1 |
| crash-resume | taskfile | 1 | 3/3 | ~0.6314 | 12 | ~20 | ~12419 | ~41248 | ~264931 | 130.7 |
| crash-resume | sako | 1 | 3/3 | ~0.6580 | 11 | ~20 | ~9891 | ~50435 | ~283090 | 95.2 |
| crash-resume | none | 2 | 3/3 | ~0.4437 | 7 | ~14 | ~7603 | ~32231 | ~168385 | 87.3 |
| crash-resume | taskfile | 2 | 3/3 | ~0.6598 | 12 | ~20 | ~11665 | ~46287 | ~280680 | 116.8 |
| crash-resume | sako | 2 | 3/3 | ~0.7122 | 14 | ~22 | ~11939 | ~51210 | ~318443 | 121.9 |
| crash-resume | none | 3 | 3/3 | ~0.4889 | 6 | ~12 | ~9736 | ~33411 | ~134059 | 100.7 |
| crash-resume | taskfile | 3 | 3/3 | ~0.5907 | 9 | ~16 | ~10245 | ~43105 | ~204556 | 108.2 |
| crash-resume | sako | 3 | 3/3 | ~0.8758 | 17 | ~26 | ~13037 | ~64477 | ~495603 | 127.9 |
| three-sessions | none | 1 | 5/5 | 0.6529 | 10 | 20 | 9023 | 53437 | 224124 | 79.3 |
| three-sessions | taskfile | 1 | 5/5 | 0.7871 | 13 | 22 | 12504 | 60524 | 263726 | 107.3 |
| three-sessions | sako | 1 | 5/5 | 0.8238 | 18 | 26 | 11467 | 65969 | 333244 | 100.7 |
| three-sessions | none | 2 | 5/5 | 0.6529 | 10 | 20 | 9307 | 52775 | 222412 | 81.7 |
| three-sessions | taskfile | 2 | 5/5 | 0.7445 | 12 | 22 | 11885 | 56773 | 262746 | 101.3 |
| three-sessions | sako | 2 | 5/5 | 0.8485 | 16 | 26 | 11944 | 67801 | 335673 | 107.5 |
| three-sessions | none | 3 | 5/5 | 0.6654 | 11 | 20 | 9800 | 53239 | 217150 | 84.9 |
| three-sessions | taskfile | 3 | 5/5 | 0.7983 | 15 | 28 | 12859 | 58647 | 359232 | 108.7 |
| three-sessions | sako | 3 | 5/5 | 0.8090 | 16 | 24 | 10964 | 66251 | 298171 | 96.1 |
| peers-assigned | none | 1 | 2/2 | 0.3005 | 6 | 12 | 2945 | 27260 | 117120 | 27.6 |
| peers-assigned | taskfile | 1 | 2/2 | 0.4169 | 10 | 18 | 4767 | 34874 | 212440 | 42.8 |
| peers-assigned | sako | 1 | 2/2 | 0.4743 | 15 | 22 | 5161 | 39596 | 271272 | 58.4 |
| peers-assigned | none | 2 | 2/2 | 0.3041 | 6 | 12 | 3086 | 27369 | 117069 | 28.5 |
| peers-assigned | taskfile | 2 | 2/2 | 0.3869 | 9 | 16 | 4329 | 32994 | 181480 | 38.7 |
| peers-assigned | sako | 2 | 2/2 | 0.4736 | 11 | 20 | 4817 | 40972 | 246842 | 55.2 |
| peers-assigned | none | 3 | 2/2 | 0.2978 | 6 | 12 | 2854 | 27163 | 117079 | 26.6 |
| peers-assigned | taskfile | 3 | 2/2 | 0.4250 | 10 | 20 | 5132 | 34314 | 238764 | 46.4 |
| peers-assigned | sako | 3 | 2/2 | 0.5459 | 18 | 26 | 5546 | 45581 | 351039 | 62.4 |
| peers-together | none | 1 | 2/4 | 0.4684 | 16 | 20 | 5408 | 38943 | 243325 | 51.9 |
| peers-together | taskfile | 1 | 2/4 | 0.4365 | 10 | 20 | 4760 | 36440 | 248626 | 45.6 |
| peers-together | sako | 1 | 2/4 | 0.5252 | 13 | 22 | 5113 | 45501 | 294328 | 50.2 |
| peers-together | none | 2 | 2/4 | 0.4473 | 16 | 18 | 4726 | 38801 | 211544 | 45.2 |
| peers-together | taskfile | 2 | 2/4 | 0.4648 | 11 | 22 | 5484 | 37454 | 277013 | 52.4 |
| peers-together | sako | 2 | 2/4 | 0.4877 | 13 | 22 | 5456 | 40324 | 279454 | 53.9 |
| peers-together | none | 3 | 2/4 | 0.4689 | 12 | 18 | 6943 | 36027 | 208995 | 130.9 |
| peers-together | taskfile | 3 | 2/4 | 0.4298 | 10 | 18 | 4943 | 35976 | 215182 | 45.3 |
| peers-together | sako | 3 | 2/4 | 0.5580 | 17 | 24 | 6351 | 45765 | 323580 | 61.6 |
| peers-staggered | none | 1 | 2/4 | 0.3694 | 12 | 18 | 4504 | 29831 | 203004 | 43.6 |
| peers-staggered | taskfile | 1 | 2/4 | 0.3840 | 8 | 16 | 4203 | 32823 | 186640 | 38.9 |
| peers-staggered | sako | 1 | 2/4 | 0.4754 | 11 | 18 | 5178 | 40836 | 225383 | 49.7 |
| peers-staggered | none | 2 | 2/4 | 0.4048 | 12 | 18 | 4880 | 33090 | 211925 | 48.3 |
| peers-staggered | taskfile | 2 | 2/4 | 0.4372 | 9 | 18 | 5356 | 35757 | 219776 | 47.6 |
| peers-staggered | sako | 2 | 2/4 | 0.4800 | 12 | 22 | 5580 | 39042 | 280083 | 53.3 |
| peers-staggered | none | 3 | 2/4 | 0.4351 | 13 | 20 | 5141 | 35510 | 240673 | 52.3 |
| peers-staggered | taskfile | 3 | 2/4 | 0.4386 | 12 | 20 | 5246 | 35393 | 252190 | 48.4 |
| peers-staggered | sako | 3 | 2/4 | 0.4811 | 12 | 18 | 5514 | 40740 | 224028 | 52.5 |
| shared-checkout | none | 1 | 2/2 | 0.3338 | 7 | 14 | 3409 | 29634 | 142232 | 31.6 |
| shared-checkout | taskfile | 1 | 2/2 | 0.4886 | 15 | 28 | 6159 | 36769 | 355847 | 57.1 |
| shared-checkout | sako | 1 | 2/2 | 0.5195 | 14 | 24 | 5434 | 43496 | 313955 | 54.9 |
| shared-checkout | none | 2 | 2/2 | 0.2970 | 6 | 12 | 2905 | 26963 | 115868 | 26.6 |
| shared-checkout | taskfile | 2 | 2/2 | 0.4577 | 13 | 22 | 5759 | 36048 | 270051 | 52.8 |
| shared-checkout | sako | 2 | 2/2 | 0.4945 | 14 | 24 | 4501 | 42698 | 313929 | 48.4 |
| shared-checkout | none | 3 | 2/2 | 0.4744 | 14 | 28 | 5631 | 36648 | 342431 | 55.6 |
| shared-checkout | taskfile | 3 | 2/2 | 0.4233 | 11 | 22 | 5391 | 32893 | 261303 | 49.7 |
| shared-checkout | sako | 3 | 2/2 | 0.5036 | 13 | 24 | 4318 | 44194 | 317871 | 46.7 |
| solo-bare | none | 1 | 0/1 | 0.1906 | 5 | 10 | 2253 | 15436 | 110102 | 20.1 |
| solo-bare | taskfile | 1 | 1/1 | 0.2057 | 5 | 10 | 2526 | 16443 | 117868 | 22.2 |
| solo-bare | sako | 1 | 0/1 | 0.2552 | 7 | 14 | 2822 | 21015 | 152855 | 26.6 |
| solo-bare | none | 2 | 0/1 | 0.1798 | 5 | 10 | 2128 | 14378 | 110957 | 19.8 |
| solo-bare | taskfile | 2 | 1/1 | 0.2137 | 5 | 10 | 2715 | 16959 | 118336 | 24.0 |
| solo-bare | sako | 2 | 0/1 | 0.2406 | 6 | 14 | 3074 | 18690 | 147548 | 28.7 |
| solo-bare | none | 3 | 0/1 | 0.1876 | 5 | 10 | 2207 | 15178 | 110103 | 19.8 |
| solo-bare | taskfile | 3 | 1/1 | 0.2013 | 4 | 8 | 2535 | 16588 | 89305 | 22.1 |
| solo-bare | sako | 3 | 0/1 | 0.2867 | 7 | 14 | 3486 | 23103 | 160466 | 32.7 |
| three-sessions-bare | none | 1 | 0/5 | 0.6679 | 12 | 20 | 9160 | 55096 | 219492 | 81.3 |
| three-sessions-bare | taskfile | 1 | 5/5 | 0.7576 | 13 | 24 | 12222 | 56882 | 289832 | 104.1 |
| three-sessions-bare | sako | 1 | 5/5 | 0.9146 | 19 | 32 | 12992 | 70793 | 441593 | 117.3 |
| three-sessions-bare | none | 2 | 0/5 | 0.6672 | 10 | 20 | 9391 | 54326 | 223628 | 83.3 |
| three-sessions-bare | taskfile | 2 | 5/5 | 0.7660 | 12 | 24 | 12602 | 56911 | 292758 | 107.9 |
| three-sessions-bare | sako | 2 | 5/5 | 0.8543 | 18 | 28 | 11876 | 67866 | 368656 | 106.3 |
| three-sessions-bare | none | 3 | 0/5 | 0.6786 | 10 | 20 | 9989 | 54375 | 218828 | 88.0 |
| three-sessions-bare | taskfile | 3 | 5/5 | 0.7881 | 16 | 28 | 12686 | 57813 | 358718 | 109.3 |
| three-sessions-bare | sako | 3 | 5/5 | 0.8786 | 19 | 30 | 11805 | 70205 | 403880 | 106.4 |
| shared-checkout-bare | none | 1 | 0/2 | 0.3268 | 7 | 14 | 3468 | 28603 | 142714 | 32.7 |
| shared-checkout-bare | taskfile | 1 | 2/2 | 0.4660 | 13 | 26 | 5983 | 35155 | 324869 | 55.8 |
| shared-checkout-bare | sako | 1 | 0/2 | 0.5501 | 15 | 30 | 5788 | 45523 | 350237 | 606.5 |
| shared-checkout-bare | none | 2 | 0/2 | 0.3211 | 7 | 14 | 3181 | 28618 | 142494 | 31.2 |
| shared-checkout-bare | taskfile | 2 | 2/2 | 0.4559 | 13 | 24 | 5697 | 35334 | 295936 | 52.2 |
| shared-checkout-bare | sako | 2 | 0/2 | 0.6625 | 18 | 38 | 7754 | 51210 | 487820 | 199.2 |
| shared-checkout-bare | none | 3 | 0/2 | 0.3239 | 7 | 14 | 3370 | 28490 | 142630 | 36.7 |
| shared-checkout-bare | taskfile | 3 | 2/2 | 0.4566 | 14 | 26 | 5786 | 34529 | 322608 | 53.6 |
| shared-checkout-bare | sako | 3 | 0/2 | 0.5274 | 16 | 32 | 5999 | 41881 | 361029 | 249.0 |

## Faults and repeats

- none

