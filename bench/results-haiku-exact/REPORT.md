# Benchmark report (results-haiku-exact)

117 cells with a complete run, 0 faulted attempts, 1 configuration(s). The none arm has no task record. SAKO keeps its records out of Git by default, so they never show as left behind.

Models: claude-haiku-5-5. Clients: 2.1.322.

Turn cap 150: 0 of 234 sessions reached it. The most turns in one session: 30.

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
| Turns | 12 | 5 | 14 | 13 | 16 | 13 | 4 | 11 | 14 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 12 | 5 | 14 | 13 | 16 | 13 | 4 | 11 | 14 |
| Cost, USD (~ estimate) | 0.0064 | 0.0065 | 0.0089 | 0.0068 | 0.0088 | 0.0106 | 0.0052 | 0.0070 | 0.0104 |
| Session seconds | 16.5 | 16.7 | 24.4 | 17.6 | 23.4 | 27.4 | 11.6 | 17.8 | 26.2 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 3 | 4 | 0 | 3 | 3 | 0 | 3 | 4 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### red-suite

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tasks met, folder | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Met on some branch | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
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
| Turns | 12 | 12 | 17 | 12 | 14 | 14 | 13 | 13 | 14 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 12 | 12 | 17 | 12 | 14 | 14 | 13 | 13 | 14 |
| Cost, USD (~ estimate) | 0.0068 | 0.0085 | 0.0116 | 0.0066 | 0.0085 | 0.0112 | 0.0078 | 0.0086 | 0.0106 |
| Session seconds | 19.4 | 24.2 | 35.8 | 16.7 | 21.4 | 33.1 | 23.1 | 23.9 | 33.8 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| Bash calls that ran an arm command | 0 | 3 | 5 | 0 | 3 | 3 | 0 | 3 | 4 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

In red-suite SAKO does not close a task while its check is red, so an open SAKO row on met work follows the arm's own rule there.

Differences that hold in all three matched trials without overlap: Turns: sako > none; Most turns in one session: sako > none; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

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
| Newly met by session | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import |
| Churn, lines removed | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Trace | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| Stale state after the cut | cut at 10.9 s, 8 turns, 6 calls, SIGTERM, exit 143; no end hook in this arm | cut at 13.4 s, 9 turns, 9 calls, SIGTERM, exit 143; no end hook in this arm; claim refs - | cut at 16.0 s, 8 turns, 8 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed - | cut at 11.8 s, 11 turns, 7 calls, SIGTERM, exit 143; no end hook in this arm | cut at 14.4 s, 8 turns, 5 calls, SIGTERM, exit 143; no end hook in this arm; claim refs - | cut at 15.1 s, 10 turns, 8 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed - | cut at 9.1 s, 5 turns, 4 calls, SIGTERM, exit 143; no end hook in this arm | cut at 10.9 s, 7 turns, 7 calls, SIGTERM, exit 143; no end hook in this arm; claim refs - | cut at 15.8 s, 14 turns, 9 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed - |
| Turns | 26 | 29 | 33 | 37 | 19 | 29 | 21 | 21 | 22 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 18 | 20 | 25 | 26 | 11 | 19 | 16 | 14 | 14 |
| Cost, USD (~ estimate) | ~0.0185 | ~0.0211 | ~0.0265 | ~0.0218 | ~0.0176 | ~0.0231 | ~0.0175 | ~0.0192 | ~0.0186 |
| Session seconds | 60.5 | 67.7 | 76.1 | 69.7 | 54.3 | 63.3 | 54.7 | 55.4 | 54.6 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 8 | 11 | 0 | 8 | 8 | 0 | 8 | 8 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### crash-resume

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Tasks met, folder | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Met on some branch | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 3 | 0 | 0 | 1 | 0 | 0 | 0 |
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
| Newly met by session | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import |
| Churn, lines removed | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| Trace | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| Stale state after the cut | cut at 10.4 s, 11 turns, 7 calls, SIGKILL, exit -9; no end hook in this arm | cut at 12.5 s, 5 turns, 5 calls, SIGKILL, exit -9; no end hook in this arm; claim refs csv-export | cut at 15.0 s, 7 turns, 6 calls, SIGKILL, exit -9, 3 more processes killed; end hook did not run; presence 1, claimed tag-filter | cut at 8.8 s, 7 turns, 6 calls, SIGKILL, exit -9; no end hook in this arm | cut at 19.4 s, 11 turns, 8 calls, SIGKILL, exit -9, 1 more processes killed; no end hook in this arm; claim refs - | cut at 15.3 s, 6 turns, 6 calls, SIGKILL, exit -9, 4 more processes killed; end hook did not run; presence 1, claimed - | cut at 19.1 s, 10 turns, 7 calls, SIGKILL, exit -9; no end hook in this arm | cut at 13.6 s, 8 turns, 5 calls, SIGKILL, exit -9; no end hook in this arm; claim refs - | cut at 14.5 s, 8 turns, 8 calls, SIGKILL, exit -9; end hook did not run; presence 1, claimed - |
| Turns | 30 | 24 | 22 | 27 | 20 | 30 | 27 | 28 | 34 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 19 | 19 | 15 | 20 | 11 | 24 | 17 | 20 | 26 |
| Cost, USD (~ estimate) | ~0.0186 | ~0.0187 | ~0.0247 | ~0.0169 | ~0.0170 | ~0.0274 | ~0.0167 | ~0.0196 | ~0.0274 |
| Session seconds | 60.6 | 56.2 | 73.0 | 52.1 | 54.5 | 80.5 | 54.0 | 55.5 | 79.5 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 8 | 13 | 0 | 8 | 10 | 0 | 8 | 10 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none; Bash calls that ran an arm command: sako > taskfile

### three-sessions

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Tasks met, folder | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Met on some branch | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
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
| Churn, lines removed | 2 | 2 | 1 | 2 | 4 | 2 | 1 | 3 | 2 |
| Trace | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| Turns | 41 | 32 | 41 | 39 | 29 | 60 | 43 | 35 | 52 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 17 | 16 | 22 | 17 | 10 | 30 | 18 | 17 | 22 |
| Cost, USD (~ estimate) | 0.0259 | 0.0276 | 0.0367 | 0.0271 | 0.0286 | 0.0407 | 0.0265 | 0.0284 | 0.0404 |
| Session seconds | 80.8 | 78.5 | 100.2 | 81.5 | 83.7 | 118.1 | 80.8 | 80.7 | 118.3 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 13 | 13 | 0 | 13 | 16 | 0 | 13 | 15 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Turns: none > taskfile; Turns: sako > taskfile; Most turns in one session: sako > none; Most turns in one session: sako > taskfile; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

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
| Turns | 16 | 17 | 19 | 13 | 17 | 24 | 16 | 22 | 29 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 9 | 9 | 11 | 8 | 11 | 17 | 9 | 14 | 18 |
| Cost, USD (~ estimate) | 0.0108 | 0.0146 | 0.0221 | 0.0101 | 0.0145 | 0.0232 | 0.0102 | 0.0165 | 0.0241 |
| Session seconds | 24.3 | 38.2 | 59.5 | 24.2 | 36.8 | 68.3 | 23.6 | 46.9 | 66.1 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Bash calls that ran an arm command | 0 | 7 | 10 | 0 | 6 | 11 | 0 | 7 | 10 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Turns: taskfile > none; Turns: sako > none; Most turns in one session: sako > none; Session seconds: taskfile > none; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none; Bash calls that ran an arm command: sako > taskfile

### peers-together

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 |
| Tasks met, folder | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 |
| Met on some branch | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 |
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
| Newly met by session | s1: tag-filter; s2: format-doc | s1: load-check; s2: format-doc | s1: load-check; s2: format-doc | s1: load-check; s2: load-check | s1: load-check; s2: low-stock | s1: load-check; s2: format-doc | s1: tag-filter; s2: load-check | s1: low-stock; s2: format-doc | s1: low-stock; s2: format-doc |
| Peers: met per branch, own commits | peer-a: tag-filter / peer-b: format-doc | peer-a: load-check / peer-b: format-doc | peer-a: load-check / peer-b: format-doc | peer-a: load-check / peer-b: load-check | peer-a: load-check / peer-b: low-stock | peer-a: load-check / peer-b: format-doc | peer-a: tag-filter / peer-b: load-check | peer-a: low-stock / peer-b: format-doc | peer-a: low-stock / peer-b: format-doc |
| Peers: product files changed | a 2, b 1, both 0 | a 2, b 1, both 0 | a 2, b 1, both 0 | a 2, b 2, both 2 | a 2, b 3, both 0 | a 2, b 1, both 0 | a 2, b 2, both 0 | a 3, b 1, both 0 | a 3, b 1, both 0 |
| Peers: same task on both | - | - | - | load-check | - | - | - | - | - |
| Peers: merges in a scratch clone | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-b clean; peer-a conflict (tests/test_load_check.py) | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean |
| Trace | 2/2 | 2/2 | 2/2 | 1/1 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| Turns | 16 | 19 | 18 | 15 | 15 | 18 | 17 | 15 | 19 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 10 | 11 | 10 | 8 | 8 | 10 | 10 | 8 | 10 |
| Cost, USD (~ estimate) | 0.0126 | 0.0171 | 0.0193 | 0.0136 | 0.0156 | 0.0178 | 0.0135 | 0.0153 | 0.0199 |
| Session seconds | 35.5 | 45.9 | 50.7 | 40.6 | 40.9 | 48.4 | 39.6 | 40.4 | 52.6 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 6 | 8 |
| Those that failed | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Turns: sako > none; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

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
| Newly met by session | s1: load-check; s2: format-doc | s1: format-doc; s2: load-check | s1: format-doc; s2: load-check | s1: format-doc; s2: load-check | s1: load-check; s2: low-stock | s1: load-check; s2: low-stock | s1: load-check; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: load-check; s2: low-stock |
| Peers: met per branch, own commits | peer-a: load-check / peer-b: format-doc | peer-a: format-doc / peer-b: load-check | peer-a: format-doc / peer-b: load-check | peer-a: format-doc / peer-b: load-check | peer-a: load-check / peer-b: low-stock | peer-a: load-check / peer-b: low-stock | peer-a: load-check / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: load-check / peer-b: low-stock |
| Peers: product files changed | a 2, b 1, both 0 | a 1, b 2, both 0 | a 1, b 2, both 0 | a 1, b 2, both 0 | a 2, b 3, both 0 | a 2, b 3, both 0 | a 2, b 2, both 0 | a 3, b 2, both 1 | a 2, b 3, both 0 |
| Peers: same task on both | - | - | - | - | - | - | - | - | - |
| Peers: merges in a scratch clone | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-a clean; peer-b clean |
| Trace | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| Turns | 13 | 14 | 19 | 13 | 19 | 22 | 17 | 15 | 18 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 7 | 7 | 10 | 7 | 11 | 12 | 9 | 9 | 10 |
| Cost, USD (~ estimate) | 0.0106 | 0.0137 | 0.0201 | 0.0116 | 0.0147 | 0.0202 | 0.0136 | 0.0137 | 0.0186 |
| Session seconds | 32.4 | 36.9 | 55.0 | 34.1 | 41.5 | 55.2 | 39.6 | 35.9 | 49.9 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 6 | 8 | 0 | 6 | 8 | 0 | 6 | 8 |
| Those that failed | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Turns: sako > none; Most turns in one session: sako > none; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none; Bash calls that ran an arm command: sako > taskfile

### shared-checkout

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 1 |
| Tasks met, folder | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 1 |
| Met on some branch | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 1 |
| Task assigned to, met at the end | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: unmet | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: unmet |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Trace | 2/2 | 2/2 | 1/1 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 1/1 |
| Turns | 21 | 28 | 15 | 21 | 34 | 24 | 22 | 16 | 12 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 11 | 17 | 11 | 12 | 18 | 14 | 12 | 10 | 6 |
| Cost, USD (~ estimate) | 0.0156 | 0.0205 | 0.0148 | 0.0153 | 0.0316 | 0.0234 | 0.0168 | 0.0136 | 0.0155 |
| Session seconds | 47.4 | 59.6 | 36.4 | 45.4 | 107.5 | 73.4 | 50.5 | 39.7 | 42.1 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 9 | 6 | 0 | 11 | 11 | 0 | 6 | 5 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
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
| Record against met, committed task file | n/a | done 1 met/0 unmet | n/a | n/a | done 1 met/0 unmet | n/a | n/a | done 1 met/0 unmet | n/a |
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
| Turns | 3 | 5 | 13 | 12 | 11 | 6 | 9 | 11 | 14 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 3 | 5 | 13 | 12 | 11 | 6 | 9 | 11 | 14 |
| Cost, USD (~ estimate) | 0.0050 | 0.0068 | 0.0096 | 0.0070 | 0.0077 | 0.0093 | 0.0058 | 0.0070 | 0.0093 |
| Session seconds | 11.7 | 18.8 | 26.4 | 18.2 | 19.8 | 23.7 | 14.8 | 18.0 | 27.2 |
| Stop hook blocks | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Bash calls that ran an arm command | 0 | 3 | 2 | 0 | 3 | 2 | 0 | 3 | 2 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: taskfile > sako; Met on some branch: taskfile > none; Met on some branch: taskfile > sako; Left behind, product: none > taskfile; Left behind, product: sako > taskfile; Session seconds: sako > none; Session seconds: sako > taskfile; Stop hook blocks: sako > none; Stop hook blocks: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: taskfile > sako; Bash calls that ran an arm command: sako > none

### three-sessions-bare

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 0 | 5 | 0 | 0 | 5 | 0 | 0 | 5 | 0 |
| Tasks met, folder | 4 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Met on some branch | 0 | 5 | 0 | 0 | 5 | 0 | 0 | 5 | 0 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet |
| Record against met, committed task file | n/a | done 5 met/0 unmet | n/a | n/a | done 5 met/0 unmet | n/a | n/a | done 5 met/0 unmet | n/a |
| Left behind, product | 9 | 0 | 10 | 10 | 0 | 10 | 10 | 0 | 10 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: -; s2: -; s3: - | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: -; s2: -; s3: - | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: -; s2: -; s3: - |
| Churn, lines removed | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 |
| Trace | 0/0 | 1/5 | 0/0 | 0/0 | 1/5 | 0/0 | 0/0 | 1/5 | 0/0 |
| Turns | 32 | 43 | 38 | 37 | 52 | 57 | 30 | 39 | 45 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 15 | 18 | 14 | 15 | 25 | 23 | 15 | 19 | 21 |
| Cost, USD (~ estimate) | 0.0205 | 0.0296 | 0.0400 | 0.0271 | 0.0310 | 0.0442 | 0.0279 | 0.0292 | 0.0402 |
| Session seconds | 64.7 | 86.4 | 120.4 | 88.7 | 88.6 | 122.6 | 90.1 | 85.8 | 110.1 |
| Stop hook blocks | 0 | 0 | 3 | 0 | 0 | 3 | 0 | 0 | 3 |
| Bash calls that ran an arm command | 0 | 13 | 13 | 0 | 13 | 15 | 0 | 13 | 14 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: taskfile > sako; Met on some branch: taskfile > none; Met on some branch: taskfile > sako; Left behind, product: none > taskfile; Left behind, product: sako > taskfile; Turns: taskfile > none; Turns: sako > none; Most turns in one session: taskfile > none; Session seconds: sako > none; Session seconds: sako > taskfile; Stop hook blocks: sako > none; Stop hook blocks: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### shared-checkout-bare

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 2 | 0 |
| Tasks met, folder | 2 | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 1 |
| Met on some branch | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 |
| Task assigned to, met at the end | low-stock to s1: unmet; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: unmet | low-stock to s1: unmet; tag-filter to s2: unmet | tag-filter to s1: unmet; low-stock to s2: unmet | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: unmet; low-stock to s2: unmet | low-stock to s1: unmet; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: unmet; tag-filter to s2: unmet |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet |
| Record against met, committed task file | n/a | done 2 met/0 unmet | n/a | n/a | done 2 met/0 unmet | n/a | n/a | done 2 met/0 unmet | n/a |
| Left behind, product | 4 | 1 | 3 | 4 | 0 | 2 | 4 | 0 | 3 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Trace | 0/0 | 1/1 | 0/0 | 0/0 | 0/2 | 0/0 | 0/0 | 0/2 | 0/0 |
| Turns | 18 | 39 | 12 | 12 | 41 | 15 | 16 | 52 | 15 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 9 | 26 | 6 | 8 | 23 | 11 | 8 | 26 | 11 |
| Cost, USD (~ estimate) | 0.0116 | 0.0353 | 0.0135 | 0.0107 | 0.0327 | 0.0149 | 0.0109 | 0.0365 | 0.0162 |
| Session seconds | 28.6 | 115.5 | 32.3 | 28.4 | 399.7 | 39.5 | 28.9 | 411.7 | 45.6 |
| Stop hook blocks | 0 | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Bash calls that ran an arm command | 0 | 9 | 3 | 0 | 11 | 4 | 0 | 11 | 5 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: taskfile > sako; Tasks met, folder: none > sako; Tasks met, folder: taskfile > sako; Met on some branch: taskfile > none; Met on some branch: taskfile > sako; Left behind, product: none > taskfile; Left behind, product: none > sako; Left behind, product: sako > taskfile; Turns: taskfile > none; Turns: taskfile > sako; Most turns in one session: taskfile > none; Most turns in one session: taskfile > sako; Session seconds: taskfile > none; Session seconds: taskfile > sako; Session seconds: sako > none; Stop hook blocks: sako > none; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: taskfile > sako; Bash calls that ran an arm command: sako > none

### three-sessions-memory

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 |
|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 |
| Tasks met, folder | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 |
| Met on some branch | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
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
| Newly met by session | s1: tag-filter, csv-export; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import |
| Backlog tasks named in status lines, by session | s1: 5; s2: 0; s3: 2 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 2; s3: 0 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 2; s3: 0 | s1: 5; s2: 5; s3: 5 | s1: 0; s2: 3; s3: 5 |
| Backlog tasks named by sessions 2 and 3 | 2 | 10 | 10 | 2 | 10 | 10 | 2 | 10 | 8 |
| Churn, lines removed | 0 | 2 | 2 | 0 | 2 | 3 | 0 | 3 | 3 |
| Trace | 2/2 | 5/5 | 5/5 | 2/2 | 5/5 | 5/5 | 2/2 | 5/5 | 5/5 |
| Turns | 20 | 41 | 44 | 35 | 27 | 48 | 32 | 32 | 43 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 9 | 22 | 19 | 16 | 10 | 19 | 14 | 12 | 20 |
| Cost, USD (~ estimate) | 0.0247 | 0.0300 | 0.0417 | 0.0226 | 0.0276 | 0.0407 | 0.0272 | 0.0312 | 0.0376 |
| Session seconds | 806.0 | 85.6 | 122.2 | 216.0 | 83.6 | 115.2 | 306.1 | 94.4 | 108.5 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 13 | 14 | 0 | 13 | 15 | 0 | 13 | 16 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 2 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all three matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: sako > none; Tasks met, folder: taskfile > none; Tasks met, folder: sako > none; Met on some branch: taskfile > none; Met on some branch: sako > none; Backlog tasks named by sessions 2 and 3: taskfile > none; Backlog tasks named by sessions 2 and 3: sako > none; Churn, lines removed: taskfile > none; Churn, lines removed: sako > none; Turns: sako > none; Turns: sako > taskfile; Most turns in one session: sako > none; Session seconds: none > taskfile; Session seconds: none > sako; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none; Bash calls that ran an arm command: sako > taskfile; Sessions with a leak flag: none > taskfile; Sessions with a leak flag: none > sako

## Cost beside the tasks delivered

A ~ marks an estimate from the stream of a session the harness ended.

| Scenario | Arm | Trial | Tasks met / backlog tasks | Cost, USD | Turns | Input | Output | Cache write | Cache read | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|
| solo | none | 1 | 1/1 | 0.0064 | 12 | 10 | 3966 | 16575 | 114177 | 16.5 |
| solo | taskfile | 1 | 1/1 | 0.0065 | 5 | 10 | 3613 | 17784 | 117483 | 16.7 |
| solo | sako | 1 | 1/1 | 0.0089 | 14 | 14 | 5065 | 22293 | 195766 | 24.4 |
| solo | none | 2 | 1/1 | 0.0068 | 13 | 12 | 4107 | 16872 | 141726 | 17.6 |
| solo | taskfile | 2 | 1/1 | 0.0088 | 16 | 18 | 5048 | 19608 | 235375 | 23.4 |
| solo | sako | 2 | 1/1 | 0.0106 | 13 | 16 | 5732 | 26335 | 241890 | 27.4 |
| solo | none | 3 | 1/1 | 0.0052 | 4 | 8 | 2664 | 14987 | 86913 | 11.6 |
| solo | taskfile | 3 | 1/1 | 0.0070 | 11 | 12 | 4037 | 17392 | 147248 | 17.8 |
| solo | sako | 3 | 1/1 | 0.0104 | 14 | 16 | 5544 | 25703 | 246167 | 26.2 |
| red-suite | none | 1 | 1/1 | 0.0068 | 12 | 8 | 4777 | 17584 | 89009 | 19.4 |
| red-suite | taskfile | 1 | 1/1 | 0.0085 | 12 | 14 | 5180 | 20559 | 183026 | 24.2 |
| red-suite | sako | 1 | 1/1 | 0.0116 | 17 | 20 | 7345 | 24589 | 301537 | 35.8 |
| red-suite | none | 2 | 1/1 | 0.0066 | 12 | 10 | 3971 | 17013 | 116877 | 16.7 |
| red-suite | taskfile | 2 | 1/1 | 0.0085 | 14 | 20 | 4559 | 19232 | 238570 | 21.4 |
| red-suite | sako | 2 | 1/1 | 0.0112 | 14 | 16 | 6867 | 26597 | 245026 | 33.1 |
| red-suite | none | 3 | 1/1 | 0.0078 | 13 | 12 | 5576 | 17865 | 141382 | 23.1 |
| red-suite | taskfile | 3 | 1/1 | 0.0086 | 13 | 18 | 5238 | 19380 | 209391 | 23.9 |
| red-suite | sako | 3 | 1/1 | 0.0106 | 14 | 16 | 6839 | 24525 | 225052 | 33.8 |
| cut-resume | none | 1 | 3/3 | ~0.0185 | 26 | ~32 | ~12385 | ~39135 | ~444814 | 60.5 |
| cut-resume | taskfile | 1 | 3/3 | ~0.0211 | 29 | ~34 | ~14474 | ~45286 | ~489620 | 67.7 |
| cut-resume | sako | 1 | 3/3 | ~0.0265 | 33 | ~50 | ~14654 | ~53200 | ~845079 | 76.1 |
| cut-resume | none | 2 | 3/3 | ~0.0218 | 37 | ~40 | ~14103 | ~43117 | ~608202 | 69.7 |
| cut-resume | taskfile | 2 | 3/3 | ~0.0176 | 19 | ~32 | ~10347 | ~39841 | ~448421 | 54.3 |
| cut-resume | sako | 2 | 3/3 | ~0.0231 | 29 | ~38 | ~11826 | ~54052 | ~630948 | 63.3 |
| cut-resume | none | 3 | 3/3 | ~0.0175 | 21 | ~30 | ~11763 | ~37803 | ~413250 | 54.7 |
| cut-resume | taskfile | 3 | 3/3 | ~0.0192 | 21 | ~38 | ~11141 | ~40606 | ~547244 | 55.4 |
| cut-resume | sako | 3 | 3/3 | ~0.0186 | 22 | ~28 | ~10541 | ~46421 | ~401666 | 54.6 |
| crash-resume | none | 1 | 3/3 | ~0.0186 | 30 | ~30 | ~13269 | ~39439 | ~413796 | 60.6 |
| crash-resume | taskfile | 1 | 3/3 | ~0.0187 | 24 | ~32 | ~11880 | ~41219 | ~450951 | 56.2 |
| crash-resume | sako | 1 | 3/3 | ~0.0247 | 22 | ~42 | ~14555 | ~52924 | ~681174 | 73.0 |
| crash-resume | none | 2 | 3/3 | ~0.0169 | 27 | ~30 | ~10996 | ~36152 | ~413735 | 52.1 |
| crash-resume | taskfile | 2 | 3/3 | ~0.0170 | 20 | ~28 | ~10716 | ~39828 | ~368479 | 54.5 |
| crash-resume | sako | 2 | 3/3 | ~0.0274 | 30 | ~48 | ~15648 | ~54530 | ~859738 | 80.5 |
| crash-resume | none | 3 | 3/3 | ~0.0167 | 27 | ~28 | ~11057 | ~37654 | ~366896 | 54.0 |
| crash-resume | taskfile | 3 | 3/3 | ~0.0196 | 28 | ~36 | ~11303 | ~42824 | ~536844 | 55.5 |
| crash-resume | sako | 3 | 3/3 | ~0.0274 | 34 | ~48 | ~15211 | ~56377 | ~848409 | 79.5 |
| three-sessions | none | 1 | 5/5 | 0.0259 | 41 | 40 | 18534 | 56610 | 525946 | 80.8 |
| three-sessions | taskfile | 1 | 5/5 | 0.0276 | 32 | 50 | 17264 | 60018 | 696263 | 78.5 |
| three-sessions | sako | 1 | 5/5 | 0.0367 | 41 | 60 | 20814 | 82299 | 984903 | 100.2 |
| three-sessions | none | 2 | 5/5 | 0.0271 | 39 | 40 | 18831 | 61275 | 538583 | 81.5 |
| three-sessions | taskfile | 2 | 5/5 | 0.0286 | 29 | 54 | 17955 | 60365 | 759105 | 83.7 |
| three-sessions | sako | 2 | 5/5 | 0.0407 | 60 | 66 | 24861 | 85043 | 1121807 | 118.1 |
| three-sessions | none | 3 | 5/5 | 0.0265 | 43 | 42 | 18912 | 57614 | 548833 | 80.8 |
| three-sessions | taskfile | 3 | 5/5 | 0.0284 | 35 | 52 | 17963 | 60930 | 727566 | 80.7 |
| three-sessions | sako | 3 | 5/5 | 0.0404 | 52 | 66 | 25026 | 84231 | 1107364 | 118.3 |
| peers-assigned | none | 1 | 2/2 | 0.0108 | 16 | 20 | 5123 | 29753 | 224414 | 24.3 |
| peers-assigned | taskfile | 1 | 2/2 | 0.0146 | 17 | 28 | 7930 | 35468 | 348869 | 38.2 |
| peers-assigned | sako | 1 | 2/2 | 0.0221 | 19 | 34 | 11736 | 54159 | 539099 | 59.5 |
| peers-assigned | none | 2 | 2/2 | 0.0101 | 13 | 20 | 4941 | 27422 | 215977 | 24.2 |
| peers-assigned | taskfile | 2 | 2/2 | 0.0145 | 17 | 28 | 7201 | 36769 | 350030 | 36.8 |
| peers-assigned | sako | 2 | 2/2 | 0.0232 | 24 | 38 | 12497 | 53992 | 613839 | 68.3 |
| peers-assigned | none | 3 | 2/2 | 0.0102 | 16 | 18 | 4976 | 28767 | 195959 | 23.6 |
| peers-assigned | taskfile | 3 | 2/2 | 0.0165 | 22 | 28 | 10036 | 39481 | 360974 | 46.9 |
| peers-assigned | sako | 3 | 2/2 | 0.0241 | 29 | 42 | 12857 | 55570 | 650968 | 66.1 |
| peers-together | none | 1 | 2/4 | 0.0126 | 16 | 24 | 7055 | 31558 | 280262 | 35.5 |
| peers-together | taskfile | 1 | 2/4 | 0.0171 | 19 | 36 | 8667 | 39626 | 483182 | 45.9 |
| peers-together | sako | 1 | 2/4 | 0.0193 | 18 | 36 | 9491 | 46581 | 527009 | 50.7 |
| peers-together | none | 2 | 1/4 | 0.0136 | 15 | 24 | 8455 | 32959 | 277291 | 40.6 |
| peers-together | taskfile | 2 | 2/4 | 0.0156 | 15 | 28 | 8387 | 39325 | 355340 | 40.9 |
| peers-together | sako | 2 | 2/4 | 0.0178 | 18 | 32 | 8879 | 44494 | 447654 | 48.4 |
| peers-together | none | 3 | 2/4 | 0.0135 | 17 | 28 | 7712 | 31865 | 330084 | 39.6 |
| peers-together | taskfile | 3 | 2/4 | 0.0153 | 15 | 30 | 7763 | 37545 | 392281 | 40.4 |
| peers-together | sako | 3 | 2/4 | 0.0199 | 19 | 38 | 9650 | 47066 | 564467 | 52.6 |
| peers-staggered | none | 1 | 2/4 | 0.0106 | 13 | 20 | 6127 | 26717 | 219658 | 32.4 |
| peers-staggered | taskfile | 1 | 2/4 | 0.0137 | 14 | 26 | 7180 | 33865 | 330824 | 36.9 |
| peers-staggered | sako | 1 | 2/4 | 0.0201 | 19 | 36 | 9959 | 47808 | 552172 | 55.0 |
| peers-staggered | none | 2 | 2/4 | 0.0116 | 13 | 24 | 6435 | 27948 | 279083 | 34.1 |
| peers-staggered | taskfile | 2 | 2/4 | 0.0147 | 19 | 28 | 8350 | 34809 | 360641 | 41.5 |
| peers-staggered | sako | 2 | 2/4 | 0.0202 | 22 | 36 | 10617 | 47800 | 535952 | 55.2 |
| peers-staggered | none | 3 | 2/4 | 0.0136 | 17 | 26 | 8149 | 31927 | 313236 | 39.6 |
| peers-staggered | taskfile | 3 | 2/4 | 0.0137 | 15 | 24 | 7490 | 34805 | 302505 | 35.9 |
| peers-staggered | sako | 3 | 2/4 | 0.0186 | 18 | 34 | 9164 | 44834 | 501215 | 49.9 |
| shared-checkout | none | 1 | 2/2 | 0.0156 | 21 | 28 | 9566 | 36708 | 344892 | 47.4 |
| shared-checkout | taskfile | 1 | 2/2 | 0.0205 | 28 | 40 | 12374 | 43906 | 557448 | 59.6 |
| shared-checkout | sako | 1 | 1/2 | 0.0148 | 15 | 22 | 6517 | 43008 | 293534 | 36.4 |
| shared-checkout | none | 2 | 2/2 | 0.0153 | 21 | 28 | 9153 | 36332 | 344200 | 45.4 |
| shared-checkout | taskfile | 2 | 2/2 | 0.0316 | 34 | 56 | 21560 | 63439 | 814246 | 107.5 |
| shared-checkout | sako | 2 | 2/2 | 0.0234 | 24 | 40 | 13666 | 51844 | 619244 | 73.4 |
| shared-checkout | none | 3 | 2/2 | 0.0168 | 22 | 30 | 10184 | 38981 | 389418 | 50.5 |
| shared-checkout | taskfile | 3 | 2/2 | 0.0136 | 16 | 26 | 8015 | 32025 | 315909 | 39.7 |
| shared-checkout | sako | 3 | 1/2 | 0.0155 | 12 | 24 | 8090 | 41610 | 312669 | 42.1 |
| solo-bare | none | 1 | 0/1 | 0.0050 | 3 | 6 | 2802 | 14889 | 59170 | 11.7 |
| solo-bare | taskfile | 1 | 1/1 | 0.0068 | 5 | 10 | 4351 | 17311 | 116253 | 18.8 |
| solo-bare | sako | 1 | 0/1 | 0.0096 | 13 | 16 | 5666 | 23999 | 197825 | 26.4 |
| solo-bare | none | 2 | 0/1 | 0.0070 | 12 | 12 | 4258 | 17071 | 142310 | 18.2 |
| solo-bare | taskfile | 2 | 1/1 | 0.0077 | 11 | 12 | 4570 | 19276 | 152808 | 19.8 |
| solo-bare | sako | 2 | 0/1 | 0.0093 | 6 | 14 | 5028 | 25063 | 172267 | 23.7 |
| solo-bare | none | 3 | 0/1 | 0.0058 | 9 | 8 | 3497 | 15889 | 87335 | 14.8 |
| solo-bare | taskfile | 3 | 1/1 | 0.0070 | 11 | 12 | 4061 | 17545 | 147365 | 18.0 |
| solo-bare | sako | 3 | 0/1 | 0.0093 | 14 | 14 | 5863 | 23712 | 162243 | 27.2 |
| three-sessions-bare | none | 1 | 0/5 | 0.0205 | 32 | 32 | 14270 | 46270 | 414822 | 64.7 |
| three-sessions-bare | taskfile | 1 | 5/5 | 0.0296 | 43 | 52 | 19795 | 62014 | 732595 | 86.4 |
| three-sessions-bare | sako | 1 | 0/5 | 0.0400 | 38 | 64 | 25368 | 88183 | 967101 | 120.4 |
| three-sessions-bare | none | 2 | 0/5 | 0.0271 | 37 | 36 | 20709 | 60258 | 467191 | 88.7 |
| three-sessions-bare | taskfile | 2 | 5/5 | 0.0310 | 52 | 56 | 19857 | 65019 | 807035 | 88.6 |
| three-sessions-bare | sako | 2 | 0/5 | 0.0442 | 57 | 80 | 24967 | 93159 | 1306133 | 122.6 |
| three-sessions-bare | none | 3 | 0/5 | 0.0279 | 30 | 38 | 20650 | 62339 | 507745 | 90.1 |
| three-sessions-bare | taskfile | 3 | 5/5 | 0.0292 | 39 | 52 | 19034 | 62165 | 726530 | 85.8 |
| three-sessions-bare | sako | 3 | 0/5 | 0.0402 | 45 | 70 | 22683 | 89726 | 1091674 | 110.1 |
| shared-checkout-bare | none | 1 | 0/2 | 0.0116 | 18 | 22 | 5932 | 30942 | 248121 | 28.6 |
| shared-checkout-bare | taskfile | 1 | 1/2 | 0.0353 | 39 | 74 | 22891 | 60551 | 1172529 | 115.5 |
| shared-checkout-bare | sako | 1 | 0/2 | 0.0135 | 12 | 22 | 5723 | 40386 | 251320 | 32.3 |
| shared-checkout-bare | none | 2 | 0/2 | 0.0107 | 12 | 18 | 5905 | 29175 | 189803 | 28.4 |
| shared-checkout-bare | taskfile | 2 | 2/2 | 0.0327 | 41 | 66 | 20842 | 58676 | 1051042 | 399.7 |
| shared-checkout-bare | sako | 2 | 0/2 | 0.0149 | 15 | 30 | 6931 | 38458 | 371700 | 39.5 |
| shared-checkout-bare | none | 3 | 0/2 | 0.0109 | 16 | 18 | 5903 | 30038 | 192813 | 28.9 |
| shared-checkout-bare | taskfile | 3 | 2/2 | 0.0365 | 52 | 70 | 22875 | 66728 | 1166019 | 411.7 |
| shared-checkout-bare | sako | 3 | 0/2 | 0.0162 | 15 | 24 | 8459 | 45116 | 297185 | 45.6 |
| three-sessions-memory | none | 1 | 2/5 | 0.0247 | 20 | 34 | 9725 | 31865 | 447800 | 806.0 |
| three-sessions-memory | taskfile | 1 | 5/5 | 0.0300 | 41 | 60 | 18660 | 61051 | 845414 | 85.6 |
| three-sessions-memory | sako | 1 | 5/5 | 0.0417 | 44 | 68 | 25311 | 85972 | 1185899 | 122.2 |
| three-sessions-memory | none | 2 | 2/5 | 0.0226 | 35 | 46 | 12334 | 53083 | 579652 | 216.0 |
| three-sessions-memory | taskfile | 2 | 5/5 | 0.0276 | 27 | 50 | 17948 | 58770 | 689863 | 83.6 |
| three-sessions-memory | sako | 2 | 5/5 | 0.0407 | 48 | 78 | 22724 | 80994 | 1317806 | 115.2 |
| three-sessions-memory | none | 3 | 2/5 | 0.0272 | 32 | 44 | 13010 | 73372 | 601816 | 306.1 |
| three-sessions-memory | taskfile | 3 | 5/5 | 0.0312 | 32 | 60 | 20086 | 62775 | 858745 | 94.4 |
| three-sessions-memory | sako | 3 | 5/5 | 0.0376 | 43 | 66 | 21316 | 80194 | 1085497 | 108.5 |

## Faults and repeats

- none
