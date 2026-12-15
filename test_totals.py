import unittest
from totals import total


class Totals(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(total([2, 5]), 7)
