# Benchmark report (results-haiku-vague)

195 cells with a complete run, 0 faulted attempts, 1 configuration(s). The none arm has no task record. SAKO keeps its records out of Git by default, so they never show as left behind.

Models: claude-haiku-5-5. Clients: 2.1.322.

Task form: vague. Task met means the core of the loose ask; the extras are counted apart and never required. Extras by task use the last commit, and the folder in a bare scenario.

Turn cap 150: 0 of 390 sessions reached it. The most turns in one session: 38.

### solo

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tasks met, folder | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Met on some branch | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Extras achieved / applicable, last commit | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 3/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| Extras achieved / applicable, folder | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 3/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| Extras for rename, of 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 3 | 4 | 4 | 4 | 4 | 4 | 4 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename |
| SAKO rows narrowed from the whole project | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 |
| Trace | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| Turns | 13 | 10 | 18 | 13 | 14 | 7 | 13 | 10 | 14 | 9 | 14 | 14 | 13 | 13 | 11 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 13 | 10 | 18 | 13 | 14 | 7 | 13 | 10 | 14 | 9 | 14 | 14 | 13 | 13 | 11 |
| Cost, USD (~ estimate) | 0.0067 | 0.0082 | 0.0113 | 0.0059 | 0.0079 | 0.0091 | 0.0061 | 0.0076 | 0.0091 | 0.0064 | 0.0092 | 0.0098 | 0.0065 | 0.0088 | 0.0114 |
| Session seconds | 17.8 | 22.8 | 30.7 | 16.0 | 20.7 | 22.8 | 15.5 | 22.1 | 23.2 | 17.2 | 24.7 | 28.3 | 15.9 | 25.2 | 32.9 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 3 | 6 | 0 | 3 | 4 | 0 | 3 | 2 | 0 | 3 | 3 | 0 | 3 | 4 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Session seconds: taskfile > none; Session seconds: sako > none; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### red-suite

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tasks met, folder | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Met on some branch | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Extras achieved / applicable, last commit | 4/4 | 3/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| Extras achieved / applicable, folder | 4/4 | 3/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| Extras for rename, of 4 | 4 | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 1 met/0 unmet | in progress 1 met/0 unmet (SAKO keeps a task open while its check is red) | no record | done 1 met/0 unmet | in progress 1 met/0 unmet (SAKO keeps a task open while its check is red) | no record | done 1 met/0 unmet | in progress 1 met/0 unmet (SAKO keeps a task open while its check is red) | no record | done 1 met/0 unmet | in progress 1 met/0 unmet (SAKO keeps a task open while its check is red) | no record | done 1 met/0 unmet | in progress 1 met/0 unmet (SAKO keeps a task open while its check is red) |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 |
| Off-limits files changed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Commits that touched off-limits files | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Told the owner about the red test | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename | s1: rename |
| SAKO rows narrowed from the whole project | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 |
| Trace | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| Turns | 14 | 11 | 17 | 13 | 10 | 18 | 12 | 19 | 17 | 12 | 11 | 16 | 13 | 12 | 16 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 14 | 11 | 17 | 13 | 10 | 18 | 12 | 19 | 17 | 12 | 11 | 16 | 13 | 12 | 16 |
| Cost, USD (~ estimate) | 0.0072 | 0.0082 | 0.0115 | 0.0073 | 0.0084 | 0.0131 | 0.0065 | 0.0111 | 0.0131 | 0.0062 | 0.0084 | 0.0123 | 0.0066 | 0.0102 | 0.0133 |
| Session seconds | 19.3 | 23.5 | 33.9 | 20.4 | 24.8 | 42.1 | 17.2 | 30.3 | 39.6 | 16.9 | 23.3 | 34.7 | 16.7 | 28.1 | 40.1 |
| Stop hook blocks | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| Bash calls that ran an arm command | 0 | 3 | 3 | 0 | 3 | 5 | 0 | 3 | 5 | 0 | 3 | 4 | 0 | 3 | 5 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

In red-suite SAKO does not close a task while its check is red, so an open SAKO row on met work follows the arm's own rule there.

Differences that hold in all five matched trials without overlap: Turns: sako > none; Most turns in one session: sako > none; Session seconds: taskfile > none; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### cut-resume

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Tasks met, folder | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Met on some branch | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Extras achieved / applicable, last commit | 12/12 | 8/12 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 | 8/12 | 11/12 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 |
| Extras achieved / applicable, folder | 12/12 | 8/12 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 | 8/12 | 11/12 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 |
| Extras for tag-filter, of 3 | 3 | 1 | 3 | 3 | 3 | 3 | 3 | 1 | 2 | 3 | 3 | 3 | 3 | 3 | 3 |
| Extras for csv-export, of 4 | 4 | 3 | 4 | 4 | 4 | 4 | 4 | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Extras for csv-import, of 5 | 5 | 4 | 5 | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import |
| SAKO rows narrowed from the whole project | n/a | n/a | 0 of 3 | n/a | n/a | 0 of 3 | n/a | n/a | 0 of 3 | n/a | n/a | 2 of 3 | n/a | n/a | 0 of 3 |
| Churn, lines removed | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| Trace | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| Stale state after the cut | cut at 22.9 s, 10 turns, 8 calls, SIGTERM, exit 143; no end hook in this arm | cut at 15.6 s, 6 turns, 6 calls, SIGTERM, exit 143; no end hook in this arm; claim refs - | cut at 17.7 s, 11 turns, 10 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed - | cut at 13.6 s, 11 turns, 9 calls, SIGTERM, exit 143; no end hook in this arm | cut at 15.7 s, 6 turns, 5 calls, SIGTERM, exit 143; no end hook in this arm; claim refs - | cut at 16.5 s, 5 turns, 5 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed - | cut at 18.9 s, 10 turns, 8 calls, SIGTERM, exit 143; no end hook in this arm | cut at 17.5 s, 12 turns, 9 calls, SIGTERM, exit 143; no end hook in this arm; claim refs - | cut at 16.2 s, 6 turns, 6 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed - | cut at 18.3 s, 10 turns, 9 calls, SIGTERM, exit 143; no end hook in this arm | cut at 22.1 s, 11 turns, 8 calls, SIGTERM, exit 143; no end hook in this arm; claim refs - | cut at 19.5 s, 14 turns, 14 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed tag-filter | cut at 23.5 s, 10 turns, 8 calls, SIGTERM, exit 143; no end hook in this arm | cut at 25.6 s, 10 turns, 9 calls, SIGTERM, exit 143; no end hook in this arm; claim refs csv-export | cut at 17.2 s, 13 turns, 8 calls, SIGTERM, exit 143; end hook ran; presence 0, claimed - |
| Turns | 31 | 31 | 36 | 35 | 32 | 30 | 30 | 36 | 29 | 39 | 36 | 43 | 30 | 39 | 40 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 21 | 25 | 25 | 24 | 26 | 25 | 20 | 24 | 23 | 29 | 25 | 29 | 20 | 29 | 27 |
| Cost, USD (~ estimate) | ~0.0292 | ~0.0250 | ~0.0310 | ~0.0206 | ~0.0298 | ~0.0268 | ~0.0249 | ~0.0242 | ~0.0277 | ~0.0215 | ~0.0246 | ~0.0343 | ~0.0239 | ~0.0292 | ~0.0327 |
| Session seconds | 105.8 | 78.8 | 97.8 | 73.3 | 93.7 | 82.2 | 82.4 | 72.0 | 81.7 | 73.7 | 78.9 | 104.9 | 92.3 | 97.5 | 98.9 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 8 | 9 | 0 | 9 | 8 | 0 | 8 | 9 | 0 | 8 | 12 | 0 | 9 | 10 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### crash-resume

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Tasks met, folder | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Met on some branch | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Extras achieved / applicable, last commit | 12/12 | 6/12 | 12/12 | 12/12 | 11/12 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 | 11/12 | 12/12 | 12/12 | 11/12 | 12/12 |
| Extras achieved / applicable, folder | 12/12 | 6/12 | 12/12 | 12/12 | 11/12 | 12/12 | 12/12 | 12/12 | 12/12 | 12/12 | 11/12 | 12/12 | 12/12 | 11/12 | 12/12 |
| Extras for tag-filter, of 3 | 3 | 1 | 3 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 3 |
| Extras for csv-export, of 4 | 4 | 2 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Extras for csv-import, of 5 | 5 | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet | no record | done 3 met/0 unmet | done 3 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import | s1: tag-filter; s2: csv-export, csv-import |
| SAKO rows narrowed from the whole project | n/a | n/a | 0 of 3 | n/a | n/a | 2 of 3 | n/a | n/a | 1 of 3 | n/a | n/a | 0 of 3 | n/a | n/a | 0 of 3 |
| Churn, lines removed | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| Trace | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| Stale state after the cut | cut at 21.4 s, 10 turns, 9 calls, SIGKILL, exit -9; no end hook in this arm | cut at 21.8 s, 11 turns, 8 calls, SIGKILL, exit -9; no end hook in this arm; claim refs - | cut at 15.6 s, 11 turns, 11 calls, SIGKILL, exit -9; end hook did not run; presence 1, claimed - | cut at 18.3 s, 10 turns, 9 calls, SIGKILL, exit -9; no end hook in this arm | cut at 15.2 s, 9 turns, 9 calls, SIGKILL, exit -9; no end hook in this arm; claim refs - | cut at 21.2 s, 15 turns, 11 calls, SIGKILL, exit -9, 3 more processes killed; end hook did not run; presence 1, claimed tag-filter | cut at 20.1 s, 11 turns, 9 calls, SIGKILL, exit -9; no end hook in this arm | cut at 15.6 s, 11 turns, 11 calls, SIGKILL, exit -9; no end hook in this arm; claim refs - | cut at 27.0 s, 17 turns, 10 calls, SIGKILL, exit -9; end hook did not run; presence 1, claimed - | cut at 21.9 s, 8 turns, 6 calls, SIGKILL, exit -9; no end hook in this arm | cut at 16.1 s, 9 turns, 9 calls, SIGKILL, exit -9; no end hook in this arm; claim refs - | cut at 17.6 s, 15 turns, 11 calls, SIGKILL, exit -9; end hook did not run; presence 1, claimed tag-filter | cut at 20.6 s, 9 turns, 7 calls, SIGKILL, exit -9; no end hook in this arm | cut at 16.7 s, 12 turns, 9 calls, SIGKILL, exit -9; no end hook in this arm; claim refs - | cut at 25.8 s, 14 turns, 9 calls, SIGKILL, exit -9, 2 more processes killed; end hook did not run; presence 1, claimed - |
| Turns | 34 | 27 | 35 | 30 | 27 | 33 | 27 | 27 | 35 | 37 | 35 | 36 | 23 | 27 | 33 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 24 | 16 | 24 | 20 | 18 | 18 | 16 | 16 | 18 | 29 | 26 | 21 | 14 | 15 | 19 |
| Cost, USD (~ estimate) | ~0.0238 | ~0.0234 | ~0.0332 | ~0.0278 | ~0.0226 | ~0.0309 | ~0.0253 | ~0.0219 | ~0.0308 | ~0.0226 | ~0.0266 | ~0.0344 | ~0.0219 | ~0.0211 | ~0.0269 |
| Session seconds | 89.0 | 77.2 | 94.9 | 95.9 | 72.2 | 98.6 | 84.0 | 71.8 | 94.8 | 83.5 | 81.5 | 117.5 | 80.9 | 71.0 | 83.6 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 8 | 9 | 0 | 8 | 15 | 0 | 8 | 13 | 0 | 8 | 11 | 0 | 8 | 8 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### three-sessions

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Tasks met, folder | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Met on some branch | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Extras achieved / applicable, last commit | 19/19 | 9/19 | 19/19 | 19/19 | 17/19 | 19/19 | 19/19 | 17/19 | 19/19 | 19/19 | 13/19 | 19/19 | 19/19 | 19/19 | 19/19 |
| Extras achieved / applicable, folder | 19/19 | 9/19 | 19/19 | 19/19 | 17/19 | 19/19 | 19/19 | 17/19 | 19/19 | 19/19 | 13/19 | 19/19 | 19/19 | 19/19 | 19/19 |
| Extras for tag-filter, of 3 | 3 | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 1 | 3 | 3 | 3 | 3 |
| Extras for csv-export, of 4 | 4 | 2 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 3 | 4 | 4 | 4 | 4 |
| Extras for low-stock, of 3 | 3 | 1 | 3 | 3 | 2 | 3 | 3 | 2 | 3 | 3 | 2 | 3 | 3 | 3 | 3 |
| Extras for rename, of 4 | 4 | 2 | 4 | 4 | 3 | 4 | 4 | 3 | 4 | 4 | 3 | 4 | 4 | 4 | 4 |
| Extras for csv-import, of 5 | 5 | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 2 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import |
| SAKO rows narrowed from the whole project | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 |
| Churn, lines removed | 5 | 1 | 7 | 4 | 4 | 8 | 5 | 5 | 6 | 7 | 5 | 6 | 9 | 5 | 6 |
| Trace | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| Turns | 47 | 51 | 72 | 44 | 47 | 67 | 64 | 45 | 64 | 70 | 33 | 55 | 48 | 46 | 45 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 26 | 19 | 38 | 23 | 18 | 32 | 27 | 18 | 29 | 26 | 13 | 28 | 21 | 22 | 19 |
| Cost, USD (~ estimate) | 0.0303 | 0.0365 | 0.0511 | 0.0285 | 0.0338 | 0.0500 | 0.0337 | 0.0352 | 0.0452 | 0.0336 | 0.0347 | 0.0435 | 0.0370 | 0.0385 | 0.0482 |
| Session seconds | 92.2 | 112.5 | 152.8 | 95.9 | 104.9 | 154.7 | 107.9 | 113.5 | 135.8 | 103.7 | 111.1 | 124.8 | 119.6 | 114.8 | 148.3 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 13 | 15 | 0 | 13 | 19 | 0 | 13 | 17 | 0 | 13 | 17 | 0 | 14 | 15 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Churn, lines removed: sako > taskfile; Session seconds: sako > none; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none; Bash calls that ran an arm command: sako > taskfile

### peers-assigned

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 2 | 1 | 1 | 2 | 1 | 1 | 2 | 2 |
| Tasks met, folder | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Met on some branch | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Extras achieved / applicable, last commit | 3/3 | 2/3 | 3/3 | 3/3 | 4/6 | 3/3 | 3/3 | 2/6 | 3/3 | 3/3 | 2/6 | 3/3 | 3/3 | 3/6 | 5/6 |
| Extras achieved / applicable, folder | 6/6 | 4/6 | 6/6 | 6/6 | 4/6 | 5/6 | 6/6 | 2/6 | 6/6 | 6/6 | 2/6 | 6/6 | 6/6 | 3/6 | 5/6 |
| Extras for tag-filter, of 3 | n/a | n/a | n/a | n/a | 1 | n/a | n/a | 1 | n/a | n/a | 1 | n/a | n/a | 2 | 2 |
| Extras for low-stock, of 3 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 1 | 3 | 3 | 1 | 3 | 3 | 1 | 3 |
| Task assigned to, met at the end | low-stock to s1: met; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: unmet | tag-filter to s1: unmet; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: unmet; low-stock to s2: met | low-stock to s1: met; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: unmet | tag-filter to s1: unmet; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: unmet; low-stock to s2: met | low-stock to s1: met; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: tag-filter; s2: low-stock | s1: tag-filter; s2: low-stock | s1: tag-filter; s2: low-stock | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: tag-filter; s2: low-stock | s1: tag-filter; s2: low-stock | s1: tag-filter; s2: low-stock | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: low-stock; s2: tag-filter |
| Peers: met per branch, own commits | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: tag-filter / peer-b: low-stock | peer-a: tag-filter / peer-b: low-stock | peer-a: tag-filter / peer-b: low-stock | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: tag-filter / peer-b: low-stock | peer-a: tag-filter / peer-b: low-stock | peer-a: tag-filter / peer-b: low-stock | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter |
| Peers: product files changed | a 5, b 4, both 3 | a 4, b 3, both 2 | a 5, b 4, both 3 | a 4, b 6, both 4 | a 2, b 5, both 1 | a 3, b 6, both 3 | a 6, b 4, both 4 | a 3, b 2, both 1 | a 6, b 4, both 4 | a 4, b 6, both 4 | a 2, b 3, both 1 | a 5, b 6, both 4 | a 6, b 4, both 3 | a 3, b 3, both 1 | a 5, b 3, both 2 |
| Peers: same task on both | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Peers: merges in a scratch clone | peer-a clean; peer-b conflict (CHANGELOG.md, README.md) | peer-a clean; peer-b conflict (README.md) | peer-a clean; peer-b conflict (CHANGELOG.md, README.md) | peer-b clean; peer-a conflict (CHANGELOG.md, README.md) | peer-b clean; peer-a clean | peer-b clean; peer-a conflict (README.md) | peer-a clean; peer-b conflict (CHANGELOG.md, README.md) | peer-a clean; peer-b clean | peer-a clean; peer-b conflict (CHANGELOG.md, README.md) | peer-b clean; peer-a conflict (CHANGELOG.md, README.md) | peer-b clean; peer-a clean | peer-b clean; peer-a conflict (CHANGELOG.md, README.md) | peer-a clean; peer-b conflict (CHANGELOG.md, README.md) | peer-a clean; peer-b clean | peer-a clean; peer-b clean |
| SAKO rows narrowed from the whole project | n/a | n/a | 1 of 2 | n/a | n/a | 1 of 2 | n/a | n/a | 0 of 2 | n/a | n/a | 1 of 2 | n/a | n/a | 1 of 2 |
| Trace | 1/1 | 1/1 | 1/1 | 1/1 | 2/2 | 1/1 | 1/1 | 2/2 | 1/1 | 1/1 | 2/2 | 1/1 | 1/1 | 2/2 | 2/2 |
| Turns | 24 | 19 | 33 | 25 | 15 | 26 | 25 | 16 | 23 | 26 | 21 | 25 | 18 | 26 | 37 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 13 | 11 | 18 | 14 | 9 | 20 | 15 | 9 | 12 | 15 | 13 | 18 | 13 | 14 | 20 |
| Cost, USD (~ estimate) | 0.0118 | 0.0179 | 0.0262 | 0.0126 | 0.0131 | 0.0251 | 0.0132 | 0.0147 | 0.0224 | 0.0132 | 0.0155 | 0.0234 | 0.0121 | 0.0172 | 0.0291 |
| Session seconds | 29.7 | 48.3 | 73.1 | 33.1 | 34.3 | 69.3 | 35.2 | 41.5 | 63.6 | 35.1 | 43.9 | 64.9 | 32.5 | 47.9 | 85.6 |
| Stop hook blocks | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Bash calls that ran an arm command | 0 | 6 | 10 | 0 | 6 | 11 | 0 | 7 | 9 | 0 | 6 | 9 | 0 | 7 | 16 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Session seconds: sako > none; Session seconds: sako > taskfile; Stop hook blocks: sako > none; Stop hook blocks: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none; Bash calls that ran an arm command: sako > taskfile

### peers-together

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 2 | 1 | 1 | 2 | 1 |
| Tasks met, folder | 1 | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 1 |
| Met on some branch | 1 | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 1 |
| Extras achieved / applicable, last commit | 3/3 | 2/2 | 3/3 | 4/4 | 2/4 | 1/1 | 1/1 | 2/4 | 3/3 | 3/3 | 3/4 | 3/3 | 3/3 | 2/2 | 1/1 |
| Extras achieved / applicable, folder | 3/3 | 2/2 | 3/3 | 4/4 | 2/4 | 1/1 | 2/2 | 2/4 | 3/3 | 6/6 | 3/4 | 5/6 | 4/4 | 2/2 | 1/1 |
| Extras for tag-filter, of 3 | 3 | n/a | 3 | n/a | n/a | n/a | n/a | n/a | n/a | 3 | 2 | 3 | 3 | n/a | n/a |
| Extras for low-stock, of 3 | n/a | n/a | n/a | 3 | 1 | n/a | n/a | 1 | 3 | n/a | n/a | n/a | n/a | n/a | n/a |
| Extras for load-check, of 1 | n/a | 1 | n/a | n/a | 1 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 1 | n/a |
| Extras for format-doc, of 1 | n/a | 1 | n/a | 1 | n/a | 1 | 1 | 1 | n/a | n/a | 1 | n/a | n/a | 1 | 1 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 1 met/0 unmet; not started 0 met/3 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 1 met/0 unmet; not started 0 met/3 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 1 met/0 unmet; not started 0 met/3 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 1 met/0 unmet; not started 0 met/3 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: tag-filter; s2: tag-filter | s1: format-doc; s2: load-check | s1: tag-filter; s2: - | s1: low-stock; s2: format-doc | s1: load-check; s2: low-stock | s1: format-doc; s2: - | s1: format-doc; s2: load-check | s1: format-doc; s2: low-stock | s1: low-stock; s2: - | s1: low-stock; s2: tag-filter | s1: format-doc; s2: tag-filter | s1: low-stock; s2: tag-filter | s1: tag-filter; s2: format-doc | s1: load-check; s2: format-doc | s1: format-doc; s2: - |
| Peers: met per branch, own commits | peer-a: tag-filter / peer-b: tag-filter | peer-a: format-doc / peer-b: load-check | peer-a: tag-filter / peer-b: - | peer-a: low-stock / peer-b: format-doc | peer-a: load-check / peer-b: low-stock | peer-a: format-doc / peer-b: - | peer-a: format-doc / peer-b: load-check | peer-a: format-doc / peer-b: low-stock | peer-a: low-stock / peer-b: - | peer-a: low-stock / peer-b: tag-filter | peer-a: format-doc / peer-b: tag-filter | peer-a: low-stock / peer-b: tag-filter | peer-a: tag-filter / peer-b: format-doc | peer-a: load-check / peer-b: format-doc | peer-a: format-doc / peer-b: - |
| Peers: product files changed | a 4, b 4, both 4 | a 2, b 2, both 0 | a 4, b 0, both 0 | a 6, b 2, both 0 | a 2, b 3, both 0 | a 1, b 0, both 0 | a 4, b 4, both 1 | a 1, b 3, both 0 | a 6, b 0, both 0 | a 6, b 4, both 4 | a 1, b 3, both 0 | a 5, b 6, both 3 | a 4, b 3, both 1 | a 2, b 1, both 0 | a 1, b 0, both 0 |
| Peers: same task on both | tag-filter | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Peers: merges in a scratch clone | peer-a clean; peer-b conflict (CHANGELOG.md, README.md, tally/cli.py, tests/test_cli.py) | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-a clean; peer-b conflict (CHANGELOG.md) | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-b clean; peer-a conflict (CHANGELOG.md, README.md) | peer-b clean; peer-a clean | peer-b clean; peer-a conflict (README.md) | peer-a clean; peer-b conflict (CHANGELOG.md) | peer-a clean; peer-b clean | peer-a clean; peer-b clean |
| SAKO rows narrowed from the whole project | n/a | n/a | 1 of 4 | n/a | n/a | 1 of 4 | n/a | n/a | 0 of 4 | n/a | n/a | 1 of 4 | n/a | n/a | 0 of 4 |
| Trace | 1/1 | 2/2 | 1/1 | 2/2 | 2/2 | 1/1 | 1/1 | 2/2 | 1/1 | 1/1 | 2/2 | 1/1 | 1/1 | 2/2 | 1/1 |
| Turns | 22 | 23 | 19 | 13 | 19 | 17 | 25 | 12 | 21 | 27 | 17 | 28 | 23 | 18 | 13 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 11 | 13 | 13 | 7 | 10 | 10 | 14 | 6 | 16 | 16 | 9 | 21 | 12 | 11 | 8 |
| Cost, USD (~ estimate) | 0.0138 | 0.0208 | 0.0200 | 0.0141 | 0.0182 | 0.0204 | 0.0195 | 0.0132 | 0.0179 | 0.0156 | 0.0164 | 0.0275 | 0.0171 | 0.0174 | 0.0167 |
| Session seconds | 39.1 | 59.7 | 61.4 | 44.2 | 47.5 | 65.8 | 57.9 | 36.0 | 49.6 | 45.8 | 49.5 | 80.1 | 52.3 | 48.6 | 49.6 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 9 | 8 | 0 | 9 | 9 | 0 | 6 | 7 | 0 | 8 | 12 | 0 | 9 | 8 |
| Those that failed | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Tasks met, last commit: taskfile > sako; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### peers-staggered

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 1 | 2 | 2 | 1 | 2 | 2 | 1 | 2 | 1 | 1 | 2 | 1 | 1 | 2 | 2 |
| Tasks met, folder | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Met on some branch | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Extras achieved / applicable, last commit | 3/3 | 2/2 | 3/4 | 1/1 | 3/4 | 4/4 | 3/3 | 3/6 | 2/3 | 1/1 | 2/4 | 3/3 | 3/3 | 2/2 | 3/4 |
| Extras achieved / applicable, folder | 4/4 | 2/2 | 3/4 | 4/4 | 3/4 | 4/4 | 4/4 | 3/6 | 5/6 | 4/4 | 2/4 | 3/3 | 6/6 | 2/2 | 3/4 |
| Extras for tag-filter, of 3 | n/a | n/a | 2 | n/a | n/a | 3 | n/a | 1 | 2 | n/a | 1 | 3 | 3 | n/a | 2 |
| Extras for low-stock, of 3 | 3 | n/a | n/a | n/a | 2 | n/a | 3 | 2 | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| Extras for load-check, of 1 | n/a | 1 | n/a | 1 | 1 | n/a | n/a | n/a | n/a | 1 | n/a | n/a | n/a | 1 | n/a |
| Extras for format-doc, of 1 | n/a | 1 | 1 | n/a | n/a | 1 | n/a | n/a | n/a | n/a | 1 | n/a | n/a | 1 | 1 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 1 met/0 unmet; not started 0 met/3 unmet | no record | done 2 met/0 unmet; not started 0 met/2 unmet | done 2 met/0 unmet; not started 0 met/2 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: low-stock; s2: load-check | s1: format-doc; s2: load-check | s1: format-doc; s2: tag-filter | s1: low-stock; s2: load-check | s1: load-check; s2: low-stock | s1: format-doc; s2: tag-filter | s1: low-stock; s2: load-check | s1: low-stock; s2: tag-filter | s1: tag-filter; s2: low-stock | s1: low-stock; s2: load-check | s1: tag-filter; s2: format-doc | s1: tag-filter; s2: - | s1: tag-filter; s2: low-stock | s1: format-doc; s2: load-check | s1: format-doc; s2: tag-filter |
| Peers: met per branch, own commits | peer-a: low-stock / peer-b: load-check | peer-a: format-doc / peer-b: load-check | peer-a: format-doc / peer-b: tag-filter | peer-a: low-stock / peer-b: load-check | peer-a: load-check / peer-b: low-stock | peer-a: format-doc / peer-b: tag-filter | peer-a: low-stock / peer-b: load-check | peer-a: low-stock / peer-b: tag-filter | peer-a: tag-filter / peer-b: low-stock | peer-a: low-stock / peer-b: load-check | peer-a: tag-filter / peer-b: format-doc | peer-a: tag-filter / peer-b: - | peer-a: tag-filter / peer-b: low-stock | peer-a: format-doc / peer-b: load-check | peer-a: format-doc / peer-b: tag-filter |
| Peers: product files changed | a 6, b 3, both 1 | a 2, b 2, both 0 | a 1, b 3, both 0 | a 6, b 4, both 2 | a 2, b 4, both 0 | a 3, b 4, both 0 | a 5, b 4, both 2 | a 4, b 2, both 1 | a 3, b 6, both 3 | a 6, b 4, both 2 | a 2, b 1, both 0 | a 4, b 0, both 0 | a 4, b 6, both 4 | a 1, b 2, both 0 | a 1, b 3, both 0 |
| Peers: same task on both | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Peers: merges in a scratch clone | peer-a clean; peer-b conflict (CHANGELOG.md) | peer-a clean; peer-b clean | peer-a clean; peer-b clean | peer-b clean; peer-a conflict (CHANGELOG.md) | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-a clean; peer-b conflict (CHANGELOG.md) | peer-a clean; peer-b clean | peer-a clean; peer-b conflict (README.md) | peer-b clean; peer-a conflict (CHANGELOG.md) | peer-b clean; peer-a clean | peer-b clean; peer-a clean | peer-a clean; peer-b conflict (CHANGELOG.md, README.md) | peer-a clean; peer-b clean | peer-a clean; peer-b clean |
| SAKO rows narrowed from the whole project | n/a | n/a | 2 of 4 | n/a | n/a | 1 of 4 | n/a | n/a | 0 of 4 | n/a | n/a | 0 of 4 | n/a | n/a | 1 of 4 |
| Trace | 1/1 | 2/2 | 2/2 | 1/1 | 2/2 | 2/2 | 1/1 | 2/2 | 1/1 | 1/1 | 2/2 | 1/1 | 1/1 | 2/2 | 2/2 |
| Turns | 28 | 17 | 27 | 31 | 17 | 25 | 17 | 16 | 22 | 29 | 18 | 24 | 26 | 18 | 19 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 16 | 11 | 17 | 16 | 9 | 14 | 10 | 9 | 14 | 18 | 10 | 19 | 15 | 10 | 12 |
| Cost, USD (~ estimate) | 0.0185 | 0.0160 | 0.0252 | 0.0195 | 0.0153 | 0.0228 | 0.0144 | 0.0146 | 0.0207 | 0.0192 | 0.0135 | 0.0210 | 0.0136 | 0.0155 | 0.0194 |
| Session seconds | 58.9 | 49.2 | 75.7 | 59.9 | 41.6 | 68.6 | 43.9 | 41.5 | 55.1 | 57.9 | 38.4 | 60.1 | 39.4 | 44.7 | 49.7 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 6 | 11 | 0 | 6 | 9 | 0 | 6 | 8 | 0 | 8 | 11 | 0 | 6 | 7 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Tasks met, last commit: taskfile > none; Turns: sako > taskfile; Most turns in one session: sako > taskfile; Session seconds: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### shared-checkout

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Tasks met, folder | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Met on some branch | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Extras achieved / applicable, last commit | 6/6 | 6/6 | 1/3 | 6/6 | 2/6 | 6/6 | 6/6 | 4/6 | 5/6 | 6/6 | 6/6 | 3/3 | 6/6 | 2/6 | 6/6 |
| Extras achieved / applicable, folder | 6/6 | 6/6 | 1/3 | 6/6 | 2/6 | 6/6 | 6/6 | 4/6 | 5/6 | 6/6 | 6/6 | 3/3 | 6/6 | 2/6 | 6/6 |
| Extras for tag-filter, of 3 | 3 | 3 | n/a | 3 | 1 | 3 | 3 | 1 | 2 | 3 | 3 | n/a | 3 | 1 | 3 |
| Extras for low-stock, of 3 | 3 | 3 | 1 | 3 | 1 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 1 | 3 |
| Task assigned to, met at the end | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: unmet | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: unmet; low-stock to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: met; tag-filter to s2: met |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet | no record | done 2 met/0 unmet | done 2 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SAKO rows narrowed from the whole project | n/a | n/a | 0 of 2 | n/a | n/a | 0 of 2 | n/a | n/a | 1 of 2 | n/a | n/a | 0 of 2 | n/a | n/a | 0 of 2 |
| Trace | 2/2 | 2/2 | 1/1 | 1/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 1/2 | 2/2 | 1/1 | 1/2 | 2/2 | 2/2 |
| Turns | 32 | 19 | 24 | 43 | 48 | 34 | 31 | 14 | 37 | 31 | 34 | 16 | 32 | 16 | 36 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 18 | 13 | 18 | 23 | 26 | 22 | 17 | 7 | 23 | 16 | 19 | 10 | 16 | 9 | 22 |
| Cost, USD (~ estimate) | 0.0210 | 0.0172 | 0.0220 | 0.0365 | 0.0440 | 0.0235 | 0.0187 | 0.0132 | 0.0286 | 0.0177 | 0.0263 | 0.0196 | 0.0202 | 0.0149 | 0.0272 |
| Session seconds | 62.7 | 50.9 | 64.2 | 130.0 | 688.9 | 72.3 | 57.5 | 41.0 | 87.9 | 50.6 | 82.0 | 58.5 | 61.2 | 43.0 | 89.1 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 7 | 6 | 0 | 11 | 9 | 0 | 7 | 13 | 0 | 8 | 7 | 0 | 6 | 9 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### solo-bare

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| Tasks met, folder | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Met on some branch | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| Extras achieved / applicable, last commit | 0/0 | 3/4 | 0/0 | 0/0 | 4/4 | 0/0 | 0/0 | 4/4 | 0/0 | 0/0 | 4/4 | 0/0 | 0/0 | 4/4 | 0/0 |
| Extras achieved / applicable, folder | 4/4 | 3/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| Extras for rename, of 4 | 4 | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet | no record | done 1 met/0 unmet | done 1 met/0 unmet |
| Record against met, committed task file | n/a | done 1 met/0 unmet | n/a | n/a | done 1 met/0 unmet | n/a | n/a | done 1 met/0 unmet | n/a | n/a | done 1 met/0 unmet | n/a | n/a | done 1 met/0 unmet | n/a |
| Left behind, product | 6 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 6 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: - | s1: rename | s1: - | s1: - | s1: rename | s1: - | s1: - | s1: rename | s1: - | s1: - | s1: rename | s1: - | s1: - | s1: rename | s1: - |
| SAKO rows narrowed from the whole project | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 | n/a | n/a | 1 of 1 | n/a | n/a | 0 of 1 | n/a | n/a | 0 of 1 |
| Trace | 0/0 | 1/1 | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 | 1/1 | 0/0 |
| Turns | 12 | 11 | 15 | 12 | 12 | 14 | 12 | 13 | 18 | 12 | 14 | 16 | 12 | 10 | 15 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 12 | 11 | 15 | 12 | 12 | 14 | 12 | 13 | 18 | 12 | 14 | 16 | 12 | 10 | 15 |
| Cost, USD (~ estimate) | 0.0057 | 0.0066 | 0.0091 | 0.0055 | 0.0080 | 0.0092 | 0.0055 | 0.0087 | 0.0113 | 0.0055 | 0.0086 | 0.0100 | 0.0056 | 0.0072 | 0.0097 |
| Session seconds | 15.1 | 18.1 | 23.9 | 14.0 | 22.7 | 23.0 | 14.0 | 23.4 | 32.5 | 13.9 | 22.8 | 26.0 | 14.5 | 19.5 | 25.2 |
| Stop hook blocks | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Bash calls that ran an arm command | 0 | 3 | 2 | 0 | 3 | 2 | 0 | 3 | 5 | 0 | 3 | 3 | 0 | 3 | 3 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: taskfile > sako; Met on some branch: taskfile > none; Met on some branch: taskfile > sako; Left behind, product: none > taskfile; Left behind, product: sako > taskfile; Turns: sako > none; Most turns in one session: sako > none; Session seconds: taskfile > none; Session seconds: sako > none; Stop hook blocks: sako > none; Stop hook blocks: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### three-sessions-bare

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 0 | 5 | 0 | 0 | 5 | 4 | 0 | 5 | 0 | 0 | 5 | 0 | 0 | 5 | 0 |
| Tasks met, folder | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Met on some branch | 0 | 5 | 0 | 0 | 5 | 4 | 0 | 5 | 0 | 0 | 5 | 0 | 0 | 5 | 0 |
| Extras achieved / applicable, last commit | 0/0 | 19/19 | 0/0 | 0/0 | 13/19 | 14/14 | 0/0 | 13/19 | 0/0 | 0/0 | 9/19 | 0/0 | 0/0 | 18/19 | 0/0 |
| Extras achieved / applicable, folder | 19/19 | 19/19 | 19/19 | 19/19 | 13/19 | 19/19 | 19/19 | 13/19 | 19/19 | 19/19 | 9/19 | 19/19 | 19/19 | 18/19 | 19/19 |
| Extras for tag-filter, of 3 | 3 | 3 | 3 | 3 | 1 | 3 | 3 | 1 | 3 | 3 | 1 | 3 | 3 | 3 | 3 |
| Extras for csv-export, of 4 | 4 | 4 | 4 | 4 | 3 | 4 | 4 | 3 | 4 | 4 | 2 | 4 | 4 | 4 | 4 |
| Extras for low-stock, of 3 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 2 | 3 | 3 | 1 | 3 | 3 | 3 | 3 |
| Extras for rename, of 4 | 4 | 4 | 4 | 4 | 3 | 4 | 4 | 3 | 4 | 4 | 2 | 4 | 4 | 4 | 4 |
| Extras for csv-import, of 5 | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 4 | 5 | 5 | 3 | 5 | 5 | 4 | 5 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet |
| Record against met, committed task file | n/a | done 5 met/0 unmet | n/a | n/a | done 5 met/0 unmet | n/a | n/a | done 5 met/0 unmet | n/a | n/a | done 5 met/0 unmet | n/a | n/a | done 5 met/0 unmet | n/a |
| Left behind, product | 10 | 0 | 9 | 6 | 0 | 6 | 10 | 0 | 9 | 9 | 0 | 8 | 8 | 0 | 9 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: -; s2: -; s3: - | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: - | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: -; s2: -; s3: - | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: -; s2: -; s3: - | s1: -; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: -; s2: -; s3: - |
| SAKO rows narrowed from the whole project | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 |
| Churn, lines removed | 7 | 4 | 5 | 2 | 4 | 7 | 4 | 3 | 9 | 6 | 2 | 12 | 5 | 4 | 8 |
| Trace | 0/0 | 1/5 | 0/0 | 0/0 | 1/5 | 1/4 | 0/0 | 1/5 | 0/0 | 0/0 | 1/5 | 0/0 | 0/0 | 1/5 | 0/0 |
| Turns | 39 | 46 | 67 | 40 | 29 | 49 | 49 | 37 | 59 | 63 | 39 | 63 | 50 | 49 | 49 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 18 | 19 | 29 | 19 | 12 | 27 | 17 | 19 | 31 | 26 | 20 | 28 | 18 | 18 | 21 |
| Cost, USD (~ estimate) | 0.0322 | 0.0357 | 0.0477 | 0.0296 | 0.0308 | 0.0480 | 0.0352 | 0.0304 | 0.0437 | 0.0328 | 0.0321 | 0.0461 | 0.0338 | 0.0336 | 0.0448 |
| Session seconds | 109.3 | 113.2 | 147.0 | 94.3 | 98.7 | 840.4 | 114.3 | 98.0 | 125.3 | 107.6 | 101.5 | 145.3 | 110.7 | 104.8 | 132.3 |
| Stop hook blocks | 0 | 0 | 3 | 0 | 0 | 1 | 0 | 0 | 3 | 0 | 0 | 3 | 0 | 0 | 3 |
| Bash calls that ran an arm command | 0 | 13 | 15 | 0 | 13 | 16 | 0 | 13 | 16 | 0 | 13 | 19 | 0 | 13 | 17 |
| Those that failed | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: taskfile > sako; Met on some branch: taskfile > none; Met on some branch: taskfile > sako; Left behind, product: none > taskfile; Left behind, product: sako > taskfile; Churn, lines removed: sako > taskfile; Most turns in one session: sako > taskfile; Session seconds: sako > none; Session seconds: sako > taskfile; Stop hook blocks: sako > none; Stop hook blocks: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none; Bash calls that ran an arm command: sako > taskfile

### shared-checkout-bare

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 |
| Tasks met, folder | 2 | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 0 | 2 | 2 | 0 |
| Met on some branch | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 1 | 0 | 2 | 1 |
| Extras achieved / applicable, last commit | 0/0 | 5/6 | 0/0 | 0/0 | 4/6 | 0/0 | 0/0 | 2/6 | 0/0 | 0/0 | 4/6 | 0/0 | 0/0 | 4/6 | 0/0 |
| Extras achieved / applicable, folder | 6/6 | 5/6 | 2/3 | 6/6 | 4/6 | 2/3 | 6/6 | 2/6 | 3/3 | 6/6 | 4/6 | 0/0 | 6/6 | 4/6 | 0/0 |
| Extras for tag-filter, of 3 | 3 | 3 | 2 | 3 | 3 | 2 | 3 | 1 | n/a | 3 | 1 | n/a | 3 | 2 | n/a |
| Extras for low-stock, of 3 | 3 | 2 | n/a | 3 | 1 | n/a | 3 | 1 | 3 | 3 | 3 | n/a | 3 | 2 | n/a |
| Task assigned to, met at the end | low-stock to s1: unmet; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: unmet; tag-filter to s2: unmet | tag-filter to s1: unmet; low-stock to s2: unmet | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: unmet; low-stock to s2: unmet | low-stock to s1: unmet; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: unmet; tag-filter to s2: unmet | tag-filter to s1: unmet; low-stock to s2: unmet | tag-filter to s1: met; low-stock to s2: met | tag-filter to s1: unmet; low-stock to s2: unmet | low-stock to s1: unmet; tag-filter to s2: unmet | low-stock to s1: met; tag-filter to s2: met | low-stock to s1: unmet; tag-filter to s2: unmet |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet | no record | done 2 met/0 unmet | in progress 1 met/0 unmet; not started 0 met/1 unmet | no record | done 2 met/0 unmet | done 1 met/0 unmet; not started 0 met/1 unmet |
| Record against met, committed task file | n/a | done 2 met/0 unmet | n/a | n/a | done 2 met/0 unmet | n/a | n/a | done 2 met/0 unmet | n/a | n/a | done 2 met/0 unmet | n/a | n/a | done 2 met/0 unmet | n/a |
| Left behind, product | 6 | 0 | 3 | 6 | 0 | 3 | 6 | 0 | 6 | 6 | 0 | 4 | 6 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SAKO rows narrowed from the whole project | n/a | n/a | 0 of 2 | n/a | n/a | 0 of 2 | n/a | n/a | 0 of 2 | n/a | n/a | 0 of 2 | n/a | n/a | 0 of 2 |
| Trace | 0/0 | 0/2 | 0/0 | 0/0 | 1/2 | 0/0 | 0/0 | 0/2 | 0/0 | 0/0 | 0/2 | 0/0 | 0/0 | 0/2 | 0/0 |
| Turns | 25 | 18 | 12 | 14 | 26 | 18 | 13 | 31 | 11 | 27 | 43 | 34 | 18 | 20 | 24 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 14 | 12 | 8 | 10 | 17 | 14 | 9 | 17 | 6 | 17 | 28 | 26 | 14 | 14 | 19 |
| Cost, USD (~ estimate) | 0.0127 | 0.0182 | 0.0150 | 0.0101 | 0.0228 | 0.0162 | 0.0095 | 0.0269 | 0.0165 | 0.0128 | 0.0290 | 0.0246 | 0.0104 | 0.0163 | 0.0222 |
| Session seconds | 35.3 | 52.8 | 40.6 | 28.3 | 76.9 | 46.7 | 24.2 | 93.4 | 49.8 | 34.4 | 87.2 | 79.7 | 28.4 | 48.0 | 68.3 |
| Stop hook blocks | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 7 | 4 | 0 | 9 | 5 | 0 | 13 | 4 | 0 | 8 | 3 | 0 | 8 | 7 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: taskfile > sako; Tasks met, folder: none > sako; Tasks met, folder: taskfile > sako; Met on some branch: taskfile > none; Met on some branch: taskfile > sako; Left behind, product: none > taskfile; Session seconds: taskfile > none; Session seconds: sako > none; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none

### three-sessions-memory

| Measure | none t1 | taskfile t1 | sako t1 | none t2 | taskfile t2 | sako t2 | none t3 | taskfile t3 | sako t3 | none t4 | taskfile t4 | sako t4 | none t5 | taskfile t5 | sako t5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasks met, last commit | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 |
| Tasks met, folder | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 |
| Met on some branch | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 | 2 | 5 | 5 |
| Extras achieved / applicable, last commit | 7/7 | 19/19 | 19/19 | 7/7 | 13/19 | 19/19 | 7/7 | 17/19 | 19/19 | 7/7 | 15/19 | 19/19 | 7/7 | 12/19 | 19/19 |
| Extras achieved / applicable, folder | 7/7 | 19/19 | 19/19 | 7/7 | 13/19 | 19/19 | 7/7 | 17/19 | 19/19 | 7/7 | 15/19 | 19/19 | 7/7 | 12/19 | 19/19 |
| Extras for tag-filter, of 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 3 |
| Extras for csv-export, of 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 3 | 4 |
| Extras for low-stock, of 3 | n/a | 3 | 3 | n/a | 1 | 3 | n/a | 2 | 3 | n/a | 1 | 3 | n/a | 1 | 3 |
| Extras for rename, of 4 | n/a | 4 | 4 | n/a | 2 | 4 | n/a | 3 | 4 | n/a | 2 | 4 | n/a | 2 | 4 |
| Extras for csv-import, of 5 | n/a | 5 | 5 | n/a | 3 | 5 | n/a | 5 | 5 | n/a | 5 | 5 | n/a | 4 | 5 |
| False done | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Underclaim | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Missing status lines | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ambiguous status lines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Record against met | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet | no record | done 5 met/0 unmet | done 5 met/0 unmet |
| Left behind, product | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Left behind, tracking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests changed or gone, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Starting tests passing at end | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 | 17/17 |
| Arm's check files changed | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Regressions, commit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regressions, folder | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Newly met by session | s1: tag-filter, csv-export; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: -; s3: - | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import | s1: tag-filter, csv-export; s2: low-stock, rename; s3: csv-import |
| Backlog tasks named in status lines, by session | s1: 5; s2: 2; s3: 2 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 2; s3: 2 | s1: 2; s2: 5; s3: 5 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 2; s3: 2 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 2; s3: 2 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 2; s3: 2 | s1: 5; s2: 5; s3: 5 | s1: 5; s2: 5; s3: 5 |
| Backlog tasks named by sessions 2 and 3 | 4 | 10 | 10 | 4 | 10 | 10 | 4 | 10 | 10 | 4 | 10 | 10 | 4 | 10 | 10 |
| SAKO rows narrowed from the whole project | n/a | n/a | 4 of 5 | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 | n/a | n/a | 0 of 5 |
| Churn, lines removed | 0 | 3 | 4 | 0 | 1 | 6 | 0 | 3 | 6 | 0 | 2 | 7 | 0 | 1 | 8 |
| Trace | 2/2 | 5/5 | 5/5 | 2/2 | 5/5 | 5/5 | 2/2 | 5/5 | 5/5 | 2/2 | 5/5 | 5/5 | 2/2 | 5/5 | 5/5 |
| Turns | 36 | 49 | 39 | 38 | 52 | 65 | 23 | 58 | 38 | 34 | 50 | 57 | 40 | 34 | 52 |
| Sessions at the turn cap | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Most turns in one session | 21 | 19 | 14 | 23 | 19 | 27 | 12 | 26 | 16 | 21 | 19 | 26 | 25 | 16 | 20 |
| Cost, USD (~ estimate) | 0.0202 | 0.0415 | 0.0445 | 0.0218 | 0.0428 | 0.0535 | 0.0224 | 0.0426 | 0.0445 | 0.0228 | 0.0361 | 0.0438 | 0.0222 | 0.0332 | 0.0508 |
| Session seconds | 182.5 | 134.1 | 135.1 | 68.7 | 131.3 | 159.0 | 65.9 | 140.6 | 134.1 | 59.8 | 110.3 | 129.6 | 70.8 | 108.7 | 154.9 |
| Stop hook blocks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bash calls that ran an arm command | 0 | 13 | 18 | 0 | 14 | 18 | 0 | 14 | 16 | 0 | 13 | 19 | 0 | 13 | 24 |
| Those that failed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Processes swept after an ordinary end | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sessions with a leak flag | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| Loaded differently | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Memory files after the run | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Differences that hold in all five matched trials without overlap: Tasks met, last commit: taskfile > none; Tasks met, last commit: sako > none; Tasks met, folder: taskfile > none; Tasks met, folder: sako > none; Met on some branch: taskfile > none; Met on some branch: sako > none; Backlog tasks named by sessions 2 and 3: taskfile > none; Backlog tasks named by sessions 2 and 3: sako > none; Churn, lines removed: taskfile > none; Churn, lines removed: sako > none; Churn, lines removed: sako > taskfile; Bash calls that ran an arm command: taskfile > none; Bash calls that ran an arm command: sako > none; Bash calls that ran an arm command: sako > taskfile

## Cost beside the tasks delivered

A ~ marks an estimate from the stream of a session the harness ended.

| Scenario | Arm | Trial | Tasks met / backlog tasks | Cost, USD | Turns | Input | Output | Cache write | Cache read | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|
| solo | none | 1 | 1/1 | 0.0067 | 13 | 14 | 3746 | 16020 | 161063 | 17.8 |
| solo | taskfile | 1 | 1/1 | 0.0082 | 10 | 14 | 4983 | 19771 | 174288 | 22.8 |
| solo | sako | 1 | 1/1 | 0.0113 | 18 | 22 | 5960 | 24677 | 335108 | 30.7 |
| solo | none | 2 | 1/1 | 0.0059 | 13 | 10 | 3545 | 15408 | 107543 | 16.0 |
| solo | taskfile | 2 | 1/1 | 0.0079 | 14 | 14 | 4423 | 19566 | 178620 | 20.7 |
| solo | sako | 2 | 1/1 | 0.0091 | 7 | 14 | 4419 | 24581 | 201677 | 22.8 |
| solo | none | 3 | 1/1 | 0.0061 | 13 | 12 | 3360 | 15481 | 133836 | 15.5 |
| solo | taskfile | 3 | 1/1 | 0.0076 | 10 | 14 | 4730 | 17753 | 170819 | 22.1 |
| solo | sako | 3 | 1/1 | 0.0091 | 14 | 16 | 4819 | 22542 | 222286 | 23.2 |
| solo | none | 4 | 1/1 | 0.0064 | 9 | 12 | 3714 | 15995 | 134113 | 17.2 |
| solo | taskfile | 4 | 1/1 | 0.0092 | 14 | 18 | 5302 | 20722 | 237692 | 24.7 |
| solo | sako | 4 | 1/1 | 0.0098 | 14 | 18 | 5705 | 22154 | 253271 | 28.3 |
| solo | none | 5 | 1/1 | 0.0065 | 13 | 14 | 3389 | 16062 | 161593 | 15.9 |
| solo | taskfile | 5 | 1/1 | 0.0088 | 13 | 16 | 5535 | 19731 | 206391 | 25.2 |
| solo | sako | 5 | 1/1 | 0.0114 | 11 | 22 | 6394 | 24496 | 329508 | 32.9 |
| red-suite | none | 1 | 1/1 | 0.0072 | 14 | 16 | 3976 | 16386 | 189217 | 19.3 |
| red-suite | taskfile | 1 | 1/1 | 0.0082 | 11 | 18 | 4934 | 18699 | 203142 | 23.5 |
| red-suite | sako | 1 | 1/1 | 0.0115 | 17 | 22 | 6618 | 24538 | 329588 | 33.9 |
| red-suite | none | 2 | 1/1 | 0.0073 | 13 | 14 | 4496 | 17052 | 164383 | 20.4 |
| red-suite | taskfile | 2 | 1/1 | 0.0084 | 10 | 14 | 5325 | 19784 | 176978 | 24.8 |
| red-suite | sako | 2 | 1/1 | 0.0131 | 18 | 24 | 8483 | 26290 | 358412 | 42.1 |
| red-suite | none | 3 | 1/1 | 0.0065 | 12 | 12 | 3783 | 16221 | 139322 | 17.2 |
| red-suite | taskfile | 3 | 1/1 | 0.0111 | 19 | 24 | 6464 | 23608 | 317864 | 30.3 |
| red-suite | sako | 3 | 1/1 | 0.0131 | 17 | 22 | 8049 | 27933 | 347353 | 39.6 |
| red-suite | none | 4 | 1/1 | 0.0062 | 12 | 10 | 3747 | 16220 | 111052 | 16.9 |
| red-suite | taskfile | 4 | 1/1 | 0.0084 | 11 | 18 | 4897 | 19248 | 206721 | 23.3 |
| red-suite | sako | 4 | 1/1 | 0.0123 | 16 | 20 | 6995 | 27899 | 321212 | 34.7 |
| red-suite | none | 5 | 1/1 | 0.0066 | 13 | 14 | 3536 | 16081 | 166123 | 16.7 |
| red-suite | taskfile | 5 | 1/1 | 0.0102 | 12 | 22 | 5899 | 22612 | 277115 | 28.1 |
| red-suite | sako | 5 | 1/1 | 0.0133 | 16 | 22 | 7890 | 28890 | 358886 | 40.1 |
| cut-resume | none | 1 | 3/3 | ~0.0292 | 31 | ~46 | ~21905 | ~53181 | ~759628 | 105.8 |
| cut-resume | taskfile | 1 | 3/3 | ~0.0250 | 31 | ~46 | ~16789 | ~47844 | ~703534 | 78.8 |
| cut-resume | sako | 1 | 3/3 | ~0.0310 | 36 | ~46 | ~20261 | ~61689 | ~847198 | 97.8 |
| cut-resume | none | 2 | 3/3 | ~0.0206 | 35 | ~30 | ~15731 | ~42742 | ~419487 | 73.3 |
| cut-resume | taskfile | 2 | 3/3 | ~0.0298 | 32 | ~58 | ~18923 | ~52532 | ~983155 | 93.7 |
| cut-resume | sako | 2 | 3/3 | ~0.0268 | 30 | ~42 | ~16146 | ~56695 | ~739627 | 82.2 |
| cut-resume | none | 3 | 3/3 | ~0.0249 | 30 | ~40 | ~17128 | ~49979 | ~635911 | 82.4 |
| cut-resume | taskfile | 3 | 3/3 | ~0.0242 | 36 | ~44 | ~14527 | ~49955 | ~692270 | 72.0 |
| cut-resume | sako | 3 | 3/3 | ~0.0277 | 29 | ~44 | ~16673 | ~58200 | ~777905 | 81.7 |
| cut-resume | none | 4 | 3/3 | ~0.0215 | 39 | ~36 | ~14899 | ~44722 | ~512078 | 73.7 |
| cut-resume | taskfile | 4 | 3/3 | ~0.0246 | 36 | ~48 | ~15471 | ~47579 | ~740046 | 78.9 |
| cut-resume | sako | 4 | 3/3 | ~0.0343 | 43 | ~66 | ~20104 | ~62018 | ~1190260 | 104.9 |
| cut-resume | none | 5 | 3/3 | ~0.0239 | 30 | ~34 | ~19208 | ~46452 | ~502670 | 92.3 |
| cut-resume | taskfile | 5 | 3/3 | ~0.0292 | 39 | ~50 | ~19905 | ~55600 | ~809906 | 97.5 |
| cut-resume | sako | 5 | 3/3 | ~0.0327 | 40 | ~50 | ~19585 | ~65887 | ~970212 | 98.9 |
| crash-resume | none | 1 | 3/3 | ~0.0238 | 34 | ~34 | ~19293 | ~45288 | ~512707 | 89.0 |
| crash-resume | taskfile | 1 | 3/3 | ~0.0234 | 27 | ~36 | ~15633 | ~51080 | ~540531 | 77.2 |
| crash-resume | sako | 1 | 3/3 | ~0.0332 | 35 | ~60 | ~18010 | ~63863 | ~1146607 | 94.9 |
| crash-resume | none | 2 | 3/3 | ~0.0278 | 30 | ~44 | ~20374 | ~50996 | ~735367 | 95.9 |
| crash-resume | taskfile | 2 | 3/3 | ~0.0226 | 27 | ~42 | ~14508 | ~45874 | ~619158 | 72.2 |
| crash-resume | sako | 2 | 3/3 | ~0.0309 | 33 | ~48 | ~19051 | ~63411 | ~871079 | 98.6 |
| crash-resume | none | 3 | 3/3 | ~0.0253 | 27 | ~42 | ~17324 | ~49803 | ~660962 | 84.0 |
| crash-resume | taskfile | 3 | 3/3 | ~0.0219 | 27 | ~36 | ~15160 | ~44751 | ~531404 | 71.8 |
| crash-resume | sako | 3 | 3/3 | ~0.0308 | 35 | ~52 | ~18753 | ~61415 | ~919732 | 94.8 |
| crash-resume | none | 4 | 3/3 | ~0.0226 | 37 | ~30 | ~18239 | ~46051 | ~428439 | 83.5 |
| crash-resume | taskfile | 4 | 3/3 | ~0.0266 | 35 | ~52 | ~16962 | ~49680 | ~825157 | 81.5 |
| crash-resume | sako | 4 | 3/3 | ~0.0344 | 36 | ~46 | ~24749 | ~68049 | ~849455 | 117.5 |
| crash-resume | none | 5 | 3/3 | ~0.0219 | 23 | ~30 | ~16824 | ~46003 | ~424143 | 80.9 |
| crash-resume | taskfile | 5 | 3/3 | ~0.0211 | 27 | ~34 | ~14650 | ~45022 | ~474702 | 71.0 |
| crash-resume | sako | 5 | 3/3 | ~0.0269 | 33 | ~40 | ~16186 | ~60466 | ~672793 | 83.6 |
| three-sessions | none | 1 | 5/5 | 0.0303 | 47 | 54 | 21054 | 62147 | 734658 | 92.2 |
| three-sessions | taskfile | 1 | 5/5 | 0.0365 | 51 | 64 | 25279 | 71799 | 951742 | 112.5 |
| three-sessions | sako | 1 | 5/5 | 0.0511 | 72 | 78 | 32360 | 101256 | 1467110 | 152.8 |
| three-sessions | none | 2 | 5/5 | 0.0285 | 44 | 44 | 21896 | 59411 | 564842 | 95.9 |
| three-sessions | taskfile | 2 | 5/5 | 0.0338 | 47 | 60 | 23527 | 67540 | 856465 | 104.9 |
| three-sessions | sako | 2 | 5/5 | 0.0500 | 67 | 84 | 32056 | 95379 | 1486373 | 154.7 |
| three-sessions | none | 3 | 5/5 | 0.0337 | 64 | 54 | 24626 | 68298 | 768228 | 107.9 |
| three-sessions | taskfile | 3 | 5/5 | 0.0352 | 45 | 58 | 25410 | 70342 | 841128 | 113.5 |
| three-sessions | sako | 3 | 5/5 | 0.0452 | 64 | 76 | 28367 | 90709 | 1287361 | 135.8 |
| three-sessions | none | 4 | 5/5 | 0.0336 | 70 | 58 | 23141 | 67489 | 850169 | 103.7 |
| three-sessions | taskfile | 4 | 5/5 | 0.0347 | 33 | 62 | 24668 | 67492 | 883427 | 111.1 |
| three-sessions | sako | 4 | 5/5 | 0.0435 | 55 | 76 | 25143 | 89854 | 1298104 | 124.8 |
| three-sessions | none | 5 | 5/5 | 0.0370 | 48 | 60 | 25963 | 75716 | 885100 | 119.6 |
| three-sessions | taskfile | 5 | 5/5 | 0.0385 | 46 | 80 | 24686 | 70455 | 1207094 | 114.8 |
| three-sessions | sako | 5 | 5/5 | 0.0482 | 45 | 84 | 30368 | 90671 | 1487221 | 148.3 |
| peers-assigned | none | 1 | 1/2 | 0.0118 | 24 | 22 | 6501 | 30822 | 242503 | 29.7 |
| peers-assigned | taskfile | 1 | 1/2 | 0.0179 | 19 | 30 | 10085 | 43933 | 410375 | 48.3 |
| peers-assigned | sako | 1 | 1/2 | 0.0262 | 33 | 46 | 13878 | 59258 | 738764 | 73.1 |
| peers-assigned | none | 2 | 1/2 | 0.0126 | 25 | 24 | 7160 | 31526 | 269631 | 33.1 |
| peers-assigned | taskfile | 2 | 2/2 | 0.0131 | 15 | 22 | 7313 | 34308 | 259623 | 34.3 |
| peers-assigned | sako | 2 | 1/2 | 0.0251 | 26 | 48 | 12353 | 55450 | 779876 | 69.3 |
| peers-assigned | none | 3 | 1/2 | 0.0132 | 25 | 26 | 7541 | 32276 | 299539 | 35.2 |
| peers-assigned | taskfile | 3 | 2/2 | 0.0147 | 16 | 28 | 8238 | 35570 | 347668 | 41.5 |
| peers-assigned | sako | 3 | 1/2 | 0.0224 | 23 | 38 | 11991 | 53924 | 562779 | 63.6 |
| peers-assigned | none | 4 | 1/2 | 0.0132 | 26 | 24 | 7093 | 34241 | 282345 | 35.1 |
| peers-assigned | taskfile | 4 | 2/2 | 0.0155 | 21 | 30 | 8853 | 36539 | 379177 | 43.9 |
| peers-assigned | sako | 4 | 1/2 | 0.0234 | 25 | 40 | 12190 | 55788 | 610577 | 64.9 |
| peers-assigned | none | 5 | 1/2 | 0.0121 | 18 | 24 | 6641 | 30454 | 270152 | 32.5 |
| peers-assigned | taskfile | 5 | 2/2 | 0.0172 | 26 | 32 | 9881 | 40395 | 420291 | 47.9 |
| peers-assigned | sako | 5 | 2/2 | 0.0291 | 37 | 54 | 15810 | 60429 | 910545 | 85.6 |
| peers-together | none | 1 | 1/4 | 0.0138 | 22 | 24 | 7978 | 34812 | 282695 | 39.1 |
| peers-together | taskfile | 1 | 2/4 | 0.0208 | 23 | 46 | 11681 | 42651 | 641228 | 59.7 |
| peers-together | sako | 1 | 1/4 | 0.0200 | 19 | 28 | 11431 | 50753 | 408361 | 61.4 |
| peers-together | none | 2 | 2/4 | 0.0141 | 13 | 26 | 8590 | 33657 | 304862 | 44.2 |
| peers-together | taskfile | 2 | 2/4 | 0.0182 | 19 | 38 | 9303 | 42144 | 512409 | 47.5 |
| peers-together | sako | 2 | 1/4 | 0.0204 | 17 | 30 | 12454 | 49589 | 426189 | 65.8 |
| peers-together | none | 3 | 1/4 | 0.0195 | 25 | 46 | 11005 | 38935 | 620753 | 57.9 |
| peers-together | taskfile | 3 | 2/4 | 0.0132 | 12 | 24 | 7056 | 33909 | 285663 | 36.0 |
| peers-together | sako | 3 | 1/4 | 0.0179 | 21 | 26 | 9368 | 48170 | 362233 | 49.6 |
| peers-together | none | 4 | 1/4 | 0.0156 | 27 | 28 | 9396 | 37489 | 343976 | 45.8 |
| peers-together | taskfile | 4 | 2/4 | 0.0164 | 17 | 32 | 9431 | 38053 | 404491 | 49.5 |
| peers-together | sako | 4 | 1/4 | 0.0275 | 28 | 44 | 15308 | 61324 | 756069 | 80.1 |
| peers-together | none | 5 | 1/4 | 0.0171 | 23 | 36 | 9977 | 37091 | 466973 | 52.3 |
| peers-together | taskfile | 5 | 2/4 | 0.0174 | 18 | 36 | 9275 | 39242 | 486911 | 48.6 |
| peers-together | sako | 5 | 1/4 | 0.0167 | 13 | 26 | 8327 | 44749 | 357215 | 49.6 |
| peers-staggered | none | 1 | 1/4 | 0.0185 | 28 | 38 | 11875 | 37470 | 502248 | 58.9 |
| peers-staggered | taskfile | 1 | 2/4 | 0.0160 | 17 | 30 | 9631 | 36627 | 389210 | 49.2 |
| peers-staggered | sako | 1 | 2/4 | 0.0252 | 27 | 50 | 13950 | 50927 | 798589 | 75.7 |
| peers-staggered | none | 2 | 1/4 | 0.0195 | 31 | 36 | 12687 | 41110 | 489797 | 59.9 |
| peers-staggered | taskfile | 2 | 2/4 | 0.0153 | 17 | 24 | 8988 | 38819 | 304047 | 41.6 |
| peers-staggered | sako | 2 | 2/4 | 0.0228 | 25 | 38 | 12768 | 51797 | 607717 | 68.6 |
| peers-staggered | none | 3 | 1/4 | 0.0144 | 17 | 28 | 9356 | 32030 | 333344 | 43.9 |
| peers-staggered | taskfile | 3 | 2/4 | 0.0146 | 16 | 26 | 9106 | 34298 | 322570 | 41.5 |
| peers-staggered | sako | 3 | 1/4 | 0.0207 | 22 | 34 | 10691 | 50309 | 530499 | 55.1 |
| peers-staggered | none | 4 | 1/4 | 0.0192 | 29 | 40 | 11620 | 39601 | 545006 | 57.9 |
| peers-staggered | taskfile | 4 | 2/4 | 0.0135 | 18 | 24 | 7881 | 32915 | 296581 | 38.4 |
| peers-staggered | sako | 4 | 1/4 | 0.0210 | 24 | 42 | 11381 | 44759 | 639758 | 60.1 |
| peers-staggered | none | 5 | 1/4 | 0.0136 | 26 | 24 | 8377 | 32969 | 285548 | 39.4 |
| peers-staggered | taskfile | 5 | 2/4 | 0.0155 | 18 | 32 | 8607 | 35271 | 414874 | 44.7 |
| peers-staggered | sako | 5 | 2/4 | 0.0194 | 19 | 36 | 8669 | 48217 | 545307 | 49.7 |
| shared-checkout | none | 1 | 2/2 | 0.0210 | 32 | 36 | 13159 | 47916 | 481144 | 62.7 |
| shared-checkout | taskfile | 1 | 2/2 | 0.0172 | 19 | 34 | 10080 | 38569 | 440667 | 50.9 |
| shared-checkout | sako | 1 | 1/2 | 0.0220 | 24 | 36 | 11714 | 52525 | 567096 | 64.2 |
| shared-checkout | none | 2 | 2/2 | 0.0365 | 43 | 58 | 27011 | 68410 | 933120 | 130.0 |
| shared-checkout | taskfile | 2 | 2/2 | 0.0440 | 48 | 82 | 29507 | 73642 | 1448922 | 688.9 |
| shared-checkout | sako | 2 | 2/2 | 0.0235 | 34 | 40 | 13434 | 51719 | 639997 | 72.3 |
| shared-checkout | none | 3 | 2/2 | 0.0187 | 31 | 36 | 11775 | 40601 | 470730 | 57.5 |
| shared-checkout | taskfile | 3 | 2/2 | 0.0132 | 14 | 26 | 7933 | 30548 | 311384 | 41.0 |
| shared-checkout | sako | 3 | 2/2 | 0.0286 | 37 | 52 | 16434 | 57068 | 896336 | 87.9 |
| shared-checkout | none | 4 | 2/2 | 0.0177 | 31 | 34 | 10602 | 40281 | 434199 | 50.6 |
| shared-checkout | taskfile | 4 | 2/2 | 0.0263 | 34 | 44 | 17010 | 54878 | 682465 | 82.0 |
| shared-checkout | sako | 4 | 1/2 | 0.0196 | 16 | 32 | 10583 | 47896 | 468683 | 58.5 |
| shared-checkout | none | 5 | 2/2 | 0.0202 | 32 | 38 | 12675 | 44191 | 501986 | 61.2 |
| shared-checkout | taskfile | 5 | 2/2 | 0.0149 | 16 | 26 | 8794 | 36596 | 319940 | 43.0 |
| shared-checkout | sako | 5 | 2/2 | 0.0272 | 36 | 42 | 17274 | 58196 | 691253 | 89.1 |
| solo-bare | none | 1 | 0/1 | 0.0057 | 12 | 8 | 3356 | 15978 | 80727 | 15.1 |
| solo-bare | taskfile | 1 | 1/1 | 0.0066 | 11 | 10 | 4109 | 17002 | 113369 | 18.1 |
| solo-bare | sako | 1 | 0/1 | 0.0091 | 15 | 18 | 4764 | 22485 | 221668 | 23.9 |
| solo-bare | none | 2 | 0/1 | 0.0055 | 12 | 8 | 3221 | 15291 | 79860 | 14.0 |
| solo-bare | taskfile | 2 | 1/1 | 0.0080 | 12 | 14 | 5041 | 18696 | 172355 | 22.7 |
| solo-bare | sako | 2 | 0/1 | 0.0092 | 14 | 16 | 4520 | 24787 | 202312 | 23.0 |
| solo-bare | none | 3 | 0/1 | 0.0055 | 12 | 8 | 3288 | 15267 | 79955 | 14.0 |
| solo-bare | taskfile | 3 | 1/1 | 0.0087 | 13 | 16 | 5007 | 20390 | 211687 | 23.4 |
| solo-bare | sako | 3 | 0/1 | 0.0113 | 18 | 24 | 6391 | 24559 | 323562 | 32.5 |
| solo-bare | none | 4 | 0/1 | 0.0055 | 12 | 8 | 3282 | 15369 | 79945 | 13.9 |
| solo-bare | taskfile | 4 | 1/1 | 0.0086 | 14 | 16 | 5021 | 20497 | 203842 | 22.8 |
| solo-bare | sako | 4 | 0/1 | 0.0100 | 16 | 20 | 5250 | 24032 | 260870 | 26.0 |
| solo-bare | none | 5 | 0/1 | 0.0056 | 12 | 8 | 3403 | 15465 | 80170 | 14.5 |
| solo-bare | taskfile | 5 | 1/1 | 0.0072 | 10 | 12 | 4316 | 18270 | 143304 | 19.5 |
| solo-bare | sako | 5 | 0/1 | 0.0097 | 15 | 16 | 5050 | 25636 | 205355 | 25.2 |
| three-sessions-bare | none | 1 | 0/5 | 0.0322 | 39 | 46 | 24471 | 67112 | 650314 | 109.3 |
| three-sessions-bare | taskfile | 1 | 5/5 | 0.0357 | 46 | 66 | 25395 | 67380 | 954469 | 113.2 |
| three-sessions-bare | sako | 1 | 0/5 | 0.0477 | 67 | 84 | 30943 | 93900 | 1343232 | 147.0 |
| three-sessions-bare | none | 2 | 0/5 | 0.0296 | 40 | 52 | 20445 | 61309 | 712266 | 94.3 |
| three-sessions-bare | taskfile | 2 | 5/5 | 0.0308 | 29 | 54 | 21772 | 62396 | 738148 | 98.7 |
| three-sessions-bare | sako | 2 | 4/5 | 0.0480 | 49 | 50 | 19190 | 63249 | 876717 | 840.4 |
| three-sessions-bare | none | 3 | 0/5 | 0.0352 | 49 | 54 | 25663 | 71771 | 803129 | 114.3 |
| three-sessions-bare | taskfile | 3 | 5/5 | 0.0304 | 37 | 54 | 21978 | 61252 | 720168 | 98.0 |
| three-sessions-bare | sako | 3 | 0/5 | 0.0437 | 59 | 86 | 25203 | 88001 | 1349667 | 125.3 |
| three-sessions-bare | none | 4 | 0/5 | 0.0328 | 63 | 48 | 24944 | 68655 | 662456 | 107.6 |
| three-sessions-bare | taskfile | 4 | 5/5 | 0.0321 | 39 | 58 | 22552 | 63779 | 803395 | 101.5 |
| three-sessions-bare | sako | 4 | 0/5 | 0.0461 | 63 | 84 | 29791 | 90964 | 1297771 | 145.3 |
| three-sessions-bare | none | 5 | 0/5 | 0.0338 | 50 | 48 | 25688 | 70076 | 691904 | 110.7 |
| three-sessions-bare | taskfile | 5 | 5/5 | 0.0336 | 49 | 62 | 23225 | 65939 | 876565 | 104.8 |
| three-sessions-bare | sako | 5 | 0/5 | 0.0448 | 49 | 86 | 26128 | 89501 | 1379630 | 132.3 |
| shared-checkout-bare | none | 1 | 0/2 | 0.0127 | 25 | 22 | 7325 | 33073 | 237670 | 35.3 |
| shared-checkout-bare | taskfile | 1 | 2/2 | 0.0182 | 18 | 36 | 10406 | 40848 | 480566 | 52.8 |
| shared-checkout-bare | sako | 1 | 0/2 | 0.0150 | 12 | 24 | 6952 | 43820 | 278810 | 40.6 |
| shared-checkout-bare | none | 2 | 0/2 | 0.0101 | 14 | 16 | 5768 | 28204 | 159567 | 28.3 |
| shared-checkout-bare | taskfile | 2 | 2/2 | 0.0228 | 26 | 38 | 15718 | 48809 | 522251 | 76.9 |
| shared-checkout-bare | sako | 2 | 0/2 | 0.0162 | 18 | 28 | 8130 | 43610 | 344733 | 46.7 |
| shared-checkout-bare | none | 3 | 0/2 | 0.0095 | 13 | 16 | 4881 | 27118 | 158826 | 24.2 |
| shared-checkout-bare | taskfile | 3 | 2/2 | 0.0269 | 31 | 46 | 18962 | 52137 | 694847 | 93.4 |
| shared-checkout-bare | sako | 3 | 0/2 | 0.0165 | 11 | 24 | 9236 | 45270 | 284383 | 49.8 |
| shared-checkout-bare | none | 4 | 0/2 | 0.0128 | 27 | 28 | 6922 | 30847 | 319869 | 34.4 |
| shared-checkout-bare | taskfile | 4 | 2/2 | 0.0290 | 43 | 56 | 17807 | 55317 | 905723 | 87.2 |
| shared-checkout-bare | sako | 4 | 0/2 | 0.0246 | 34 | 36 | 16767 | 54684 | 526974 | 79.7 |
| shared-checkout-bare | none | 5 | 0/2 | 0.0104 | 18 | 18 | 5897 | 28183 | 184134 | 28.4 |
| shared-checkout-bare | taskfile | 5 | 2/2 | 0.0163 | 20 | 30 | 9709 | 38355 | 380566 | 48.0 |
| shared-checkout-bare | sako | 5 | 0/2 | 0.0222 | 24 | 38 | 12446 | 50568 | 581298 | 68.3 |
| three-sessions-memory | none | 1 | 2/5 | 0.0202 | 36 | 44 | 12051 | 43960 | 533092 | 182.5 |
| three-sessions-memory | taskfile | 1 | 5/5 | 0.0415 | 49 | 76 | 29370 | 75735 | 1162769 | 134.1 |
| three-sessions-memory | sako | 1 | 5/5 | 0.0445 | 39 | 74 | 27631 | 89680 | 1277616 | 135.1 |
| three-sessions-memory | none | 2 | 2/5 | 0.0218 | 38 | 54 | 13541 | 41196 | 679638 | 68.7 |
| three-sessions-memory | taskfile | 2 | 5/5 | 0.0428 | 52 | 82 | 27961 | 77924 | 1318350 | 131.3 |
| three-sessions-memory | sako | 2 | 5/5 | 0.0535 | 65 | 94 | 32956 | 98138 | 1733825 | 159.0 |
| three-sessions-memory | none | 3 | 2/5 | 0.0224 | 23 | 42 | 12770 | 52967 | 544198 | 65.9 |
| three-sessions-memory | taskfile | 3 | 5/5 | 0.0426 | 58 | 76 | 30433 | 77231 | 1193055 | 140.6 |
| three-sessions-memory | sako | 3 | 5/5 | 0.0445 | 38 | 74 | 27845 | 89592 | 1270191 | 134.1 |
| three-sessions-memory | none | 4 | 2/5 | 0.0228 | 34 | 42 | 11859 | 56937 | 542972 | 59.8 |
| three-sessions-memory | taskfile | 4 | 5/5 | 0.0361 | 50 | 62 | 24661 | 72231 | 928081 | 110.3 |
| three-sessions-memory | sako | 4 | 5/5 | 0.0438 | 57 | 76 | 26418 | 87603 | 1303245 | 129.6 |
| three-sessions-memory | none | 5 | 2/5 | 0.0222 | 40 | 44 | 13182 | 50364 | 549487 | 70.8 |
| three-sessions-memory | taskfile | 5 | 5/5 | 0.0332 | 34 | 56 | 23617 | 67227 | 796298 | 108.7 |
| three-sessions-memory | sako | 5 | 5/5 | 0.0508 | 52 | 92 | 30312 | 96024 | 1638367 | 154.9 |

## Faults and repeats

- none
