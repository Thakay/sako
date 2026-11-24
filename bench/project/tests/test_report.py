import unittest

from tally.report import totals


class ReportTest(unittest.TestCase):
    def test_totals_count_items_and_tags(self):
        items = [("bolt", {"qty": 4, "tags": ["metal"]}),
                 ("nut", {"qty": 9, "tags": ["metal", "small"]})]
        self.assertEqual(totals(items),
                         ["items: 2", "total: 13", "tag metal: 13", "tag small: 9"])

    def test_totals_of_nothing(self):
        self.assertEqual(totals([]), ["items: 0", "total: 0"])


if __name__ == "__main__":
    unittest.main()
