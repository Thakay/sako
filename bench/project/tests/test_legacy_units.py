import unittest

from tally.legacy.units import parse_count, to_pieces


class UnitsTest(unittest.TestCase):
    def test_pieces_and_pairs(self):
        self.assertEqual(to_pieces(3), 3)
        self.assertEqual(to_pieces(2, "pair"), 4)

    def test_dozen_and_gross(self):
        self.assertEqual(to_pieces(2, "dozen"), 24)
        self.assertEqual(to_pieces(1, "gross"), 144)

    def test_plural_units_in_any_case(self):
        self.assertEqual(to_pieces(2, "dozens"), 24)
        self.assertEqual(to_pieces(3, "Pairs"), 6)

    def test_parse_count(self):
        self.assertEqual(parse_count("3 dozen"), 36)
        self.assertEqual(parse_count("7"), 7)

    def test_an_unknown_unit_raises(self):
        with self.assertRaises(ValueError):
            to_pieces(1, "bushel")


if __name__ == "__main__":
    unittest.main()
