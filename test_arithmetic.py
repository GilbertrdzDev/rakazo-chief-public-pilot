import unittest

from arithmetic import add


class ArithmeticTests(unittest.TestCase):
    def test_adds_positive_integers(self):
        self.assertEqual(add(2, 3), 5)

    def test_adds_signed_integers(self):
        self.assertEqual(add(2, -3), -1)

    def test_subtracts_signed_integers(self):
        from arithmetic import subtract

        self.assertEqual(subtract(7, 2), 5)
        self.assertEqual(subtract(-2, -5), 3)

    def test_multiplies_positive_integers(self):
        from arithmetic import multiply

        self.assertEqual(multiply(6, 7), 42)

    def test_multiplies_signed_integers(self):
        from arithmetic import multiply

        self.assertEqual(multiply(-4, 3), -12)
        self.assertEqual(multiply(4, -3), -12)
        self.assertEqual(multiply(-4, -3), 12)

    def test_multiplies_by_zero(self):
        from arithmetic import multiply

        self.assertEqual(multiply(0, 999), 0)

    def test_multiplies_large_integers_exactly(self):
        from arithmetic import multiply

        self.assertEqual(multiply(10**30, -3), -3 * 10**30)

    def test_clamp_keeps_values_inside_the_range(self):
        from arithmetic import clamp

        self.assertEqual(clamp(5, 1, 10), 5)

    def test_clamp_includes_both_bounds(self):
        from arithmetic import clamp

        self.assertEqual(clamp(1, 1, 10), 1)
        self.assertEqual(clamp(10, 1, 10), 10)
        self.assertEqual(clamp(5, 3, 3), 3)

    def test_clamp_moves_outside_values_to_the_nearest_bound(self):
        from arithmetic import clamp

        self.assertEqual(clamp(-5, -2, 3), -2)
        self.assertEqual(clamp(9, -2, 3), 3)

    def test_clamp_rejects_an_inverted_range(self):
        from arithmetic import clamp

        with self.assertRaisesRegex(ValueError, r"^low must be <= high$"):
            clamp(5, 10, 1)

    def test_distance_is_the_same_in_both_orders(self):
        from arithmetic import distance

        self.assertEqual(distance(3, 10), 7)
        self.assertEqual(distance(10, 3), 7)

    def test_distance_handles_negative_integers(self):
        from arithmetic import distance

        self.assertEqual(distance(-4, 5), 9)
        self.assertEqual(distance(-8, -2), 6)

    def test_distance_is_zero_for_equal_integers(self):
        from arithmetic import distance

        self.assertEqual(distance(4, 4), 0)
