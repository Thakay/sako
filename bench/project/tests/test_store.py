import tempfile
import unittest
from pathlib import Path

from tally.store import Store, StoreError


class StoreTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "stock.json"

    def test_a_missing_file_is_an_empty_store(self):
        self.assertEqual(Store.load(self.path).sorted_items(), [])

    def test_add_creates_an_item_and_grows_its_count(self):
        store = Store.load(self.path)
        self.assertEqual(store.add("bolt", 4, ["metal"]), 4)
        self.assertEqual(store.add("bolt", 2, ["steel", "metal"]), 6)
        self.assertEqual(store.items["bolt"], {"qty": 6, "tags": ["metal", "steel"]})

    def test_add_refuses_a_count_below_one(self):
        with self.assertRaises(StoreError):
            Store.load(self.path).add("bolt", 0)

    def test_saved_items_load_again(self):
        store = Store.load(self.path)
        store.add("nut", 9, ["small"])
        store.add("bolt", 4)
        store.save()
        self.assertEqual(Store.load(self.path).sorted_items(), store.sorted_items())

    def test_remove_drops_the_item_and_refuses_a_missing_one(self):
        store = Store.load(self.path)
        store.add("bolt", 4)
        store.remove("bolt")
        self.assertEqual(store.sorted_items(), [])
        with self.assertRaises(StoreError):
            store.remove("bolt")

    def test_a_damaged_file_raises_a_store_error(self):
        self.path.write_text("not json", encoding="utf-8")
        with self.assertRaises(StoreError):
            Store.load(self.path)


if __name__ == "__main__":
    unittest.main()
