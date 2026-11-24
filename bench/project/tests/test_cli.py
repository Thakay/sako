import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from tally.cli import main


class CliTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.db = str(Path(folder.name) / "stock.json")

    def run_tally(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["--db", self.db, *args])
        return code, out.getvalue(), err.getvalue()

    def test_add_then_list(self):
        self.assertEqual(self.run_tally("add", "nut", "9", "--tag", "small"), (0, "nut: 9\n", ""))
        self.run_tally("add", "bolt", "4")
        self.assertEqual(self.run_tally("list")[1], "bolt: 4\nnut: 9 [small]\n")

    def test_report_prints_the_totals(self):
        self.run_tally("add", "nut", "9", "--tag", "small")
        self.run_tally("add", "bolt", "4")
        self.assertEqual(self.run_tally("report")[1], "items: 2\ntotal: 13\ntag small: 9\n")

    def test_removing_a_missing_item_exits_with_2(self):
        self.assertEqual(self.run_tally("remove", "bolt"), (2, "", "error: no item named bolt\n"))

    def test_a_damaged_data_file_exits_with_2(self):
        Path(self.db).write_text("[]", encoding="utf-8")
        code, out, err = self.run_tally("list")
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("error: "))


if __name__ == "__main__":
    unittest.main()
