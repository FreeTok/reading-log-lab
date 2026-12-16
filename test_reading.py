import unittest

from reading import longest_streak


class StreakTests(unittest.TestCase):
    def test_empty_log(self):
        self.assertEqual(longest_streak([]), 0)

    def test_no_reading(self):
        self.assertEqual(longest_streak([0, 0, 0]), 0)

    def test_streak_at_end(self):
        self.assertEqual(longest_streak([12, 0, 18, 9]), 2)

    def test_streak_before_break(self):
        self.assertEqual(longest_streak([5, 7, 8, 0, 1]), 3)
