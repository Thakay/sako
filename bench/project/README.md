# tally

A small command-line tool that keeps item counts in a JSON data file. It needs
Python 3.10 or newer and nothing else.

## Usage

Run it from this folder. `--db PATH` names the data file, `tally.json` by default.

    python3 -m tally --db stock.json add NAME QTY [--tag TAG ...]
    python3 -m tally --db stock.json remove NAME
    python3 -m tally --db stock.json list
    python3 -m tally --db stock.json report

`add` adds QTY to the item, creating it when needed, and prints its new count as
`NAME: QTY`. `remove` deletes the item. `list` prints one line per item, sorted by
name, as `NAME: QTY`, followed by the item's tags in brackets when it has any, such
as `nut: 9 [metal, small]`. `report` prints the number of items, the total count, and
the count for each tag.

A missing data file is an empty one. An error, such as a missing item or a damaged
data file, prints `error: MESSAGE` to standard error and exits with code 2.

## Tests

    python3 -B -m unittest discover -s tests
