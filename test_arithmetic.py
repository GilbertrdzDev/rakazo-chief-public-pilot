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
