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
