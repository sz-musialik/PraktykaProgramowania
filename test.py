import unittest
from my_code import *

class TestAddFunction(unittest.TestCase):

    def test_empty_string_returns_zero(self):
        self.assertEqual(Add(""), 0)

    def test_single_number_returns_self(self):
        self.assertEqual(Add("1"), 1)

    def test_two_numbers_returns_sum(self):
        self.assertEqual(Add("1,15"), 16)

    def test_multiple_numbers_returns_sum(self):
        self.assertEqual(Add("17,29,30"), 76)

    def test_floating_point_input_raises_error(self):
        with self.assertRaises(ValueError):
            Add("1.5")

    def test_negative_numbers_raises_error(self):
        with self.assertRaises(ValueError):
            Add("-1,7,-5")

    def test_newline_separator_returns_sum(self):
        self.assertEqual(Add("1\n2,3"), 6)

    def test_consecutive_sepatrators_raises_error(self):
        with self.assertRaises(ValueError):
            Add("1,\n")