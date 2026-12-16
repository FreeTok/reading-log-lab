import unittest

from reading import goal_days, longest_streak, summary


class StreakTests(unittest.TestCase):
    def test_empty_log(self):
        self.assertEqual(longest_streak([]), 0)

    def test_no_reading(self):
        self.assertEqual(longest_streak([0, 0, 0]), 0)

    def test_streak_at_end(self):
        self.assertEqual(longest_streak([12, 0, 18, 9]), 2)

    def test_streak_before_break(self):
        self.assertEqual(longest_streak([5, 7, 8, 0, 1]), 3)


class GoalTests(unittest.TestCase):
    def test_includes_exact_goal(self):
        self.assertEqual(goal_days([14, 15, 16], 15), 2)

    def test_empty_log(self):
        self.assertIn("0 из 0", summary([]))

    def test_example(self):
        self.assertEqual(
            summary([12, 0, 18, 9]),
            "Прочитано страниц: 39\n"
            "Дней подряд без пропусков (рекорд): 2\n"
            "Цель от 15 страниц: 1 из 4 дн.",
        )
