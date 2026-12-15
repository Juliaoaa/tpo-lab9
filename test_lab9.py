import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add(self):
        cases = [(2, 3, 5), (-2, 3, 1), (0, 0, 0),
                 (-4, -6, -10), (0.5, 0.25, 0.75)]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertAlmostEqual(self.calc.add(a, b), expected)

    def test_divide(self):
        cases = [(10, 2, 5), (7, 2, 3.5), (-9, 3, -3),
                 (0, 5, 0), (-8, -2, 4)]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertAlmostEqual(self.calc.divide(a, b), expected)

    def test_divide_by_zero(self):
        for a in (10, 0, -5):
            with self.subTest(a=a):
                with self.assertRaisesRegex(ZeroDivisionError,
                                            "Деление на ноль"):
                    self.calc.divide(a, 0)

    def test_is_prime_number(self):
        cases = [(-7, False), (0, False), (1, False),
                 (2, True), (3, True), (4, False),
                 (17, True), (25, False), (97, True)]
        for n, expected in cases:
            with self.subTest(n=n):
                self.assertEqual(self.calc.is_prime_number(n), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
