"""Totals over the items of a store."""


def totals(items):
    """Report lines for (name, item) pairs: the number of items, the total count, and the
    count for each tag, sorted by tag."""
    by_tag = {}
    for _, item in items:
        for tag in item["tags"]:
            by_tag[tag] = by_tag.get(tag, 0) + item["qty"]
    lines = [f"items: {len(items)}", f"total: {sum(item['qty'] for _, item in items)}"]
    lines += [f"tag {tag}: {count}" for tag, count in sorted(by_tag.items())]
    return lines
