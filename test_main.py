import unittest
from main import add, subtract, multiply, divide, average


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(8, 4), 12)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(-5, 3), -15)

    def test_divide(self):
        self.assertEqual(divide(10, 4), 2.5)

    def test_average(self):
        self.assertEqual(average([3, 6, 9]), 6)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            average([])


if __name__ == "__main__":
    unittest.main()