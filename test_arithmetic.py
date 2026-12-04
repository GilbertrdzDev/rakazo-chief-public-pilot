import unittest

from arithmetic import add


class ArithmeticTests(unittest.TestCase):
    def test_adds_positive_integers(self):
        self.assertEqual(add(2, 3), 5)

    def test_adds_signed_integers(self):
        self.assertEqual(add(2, -3), -1)
