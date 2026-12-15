import unittest
from totals import total


class Totals(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(total([2, 5]), 7)

    def test_combined(self):
        self.assertEqual(total([2, 5], fee=4, credit=3), 8)

    def test_positional_rejected(self):
        with self.assertRaises(TypeError):
            total([1], 3)
