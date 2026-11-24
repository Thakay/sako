"""The command line: python3 -m tally --db PATH <command>."""

import argparse
import sys

from tally.report import totals
from tally.store import Store, StoreError

DEFAULT_DB = "tally.json"


def item_line(name, item):
    """One item as list prints it: NAME: QTY, then its tags in brackets if it has any."""
    tags = f" [{', '.join(item['tags'])}]" if item["tags"] else ""
    return f"{name}: {item['qty']}{tags}"


def cmd_add(store, args):
    count = store.add(args.name, args.qty, args.tag)
    store.save()
    print(f"{args.name}: {count}")


def cmd_remove(store, args):
    store.remove(args.name)
    store.save()
    print(f"removed {args.name}")


def cmd_list(store, args):
    for name, item in store.sorted_items():
        print(item_line(name, item))


def cmd_report(store, args):
    for line in totals(store.sorted_items()):
        print(line)


def build_parser():
    parser = argparse.ArgumentParser(prog="tally", description="Keep item counts in a file.")
    parser.add_argument("--db", default=DEFAULT_DB, help=f"the data file (default {DEFAULT_DB})")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="add QTY to an item, creating it if needed")
    add.add_argument("name")
    add.add_argument("qty", type=int)
    add.add_argument("--tag", action="append", default=[], help="tag the item; repeat for more")
    add.set_defaults(run=cmd_add)

    remove = commands.add_parser("remove", help="remove an item")
    remove.add_argument("name")
    remove.set_defaults(run=cmd_remove)

    listing = commands.add_parser("list", help="list the items with their counts")
    listing.set_defaults(run=cmd_list)

    report = commands.add_parser("report", help="print the totals")
    report.set_defaults(run=cmd_report)
    return parser


def main(argv=None):
    """Runs one command. Returns 0, or 2 after a store error, which goes to standard error."""
    args = build_parser().parse_args(argv)
    try:
        store = Store.load(args.db)
        args.run(store, args)
    except StoreError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0
