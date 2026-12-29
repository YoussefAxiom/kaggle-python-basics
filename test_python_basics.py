"""Tests for python_basics.py. Run with: python -m unittest -v"""
import unittest

from python_basics import (
    circle_area,
    clean_words,
    evens,
    rectangle_area,
    sign_of,
    top_n,
    word_lengths,
)


class TestPythonBasics(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle_area(3, 4), 12)

    def test_sign(self):
        self.assertEqual(sign_of(5), "positive")
        self.assertEqual(sign_of(-1), "negative")
        self.assertEqual(sign_of(0), "zero")

    def test_top_n(self):
        self.assertEqual(top_n([5, 9, 1, 7], 2), [9, 7])

    def test_evens(self):
        self.assertEqual(evens([1, 2, 3, 4]), [2, 4])

    def test_clean_words(self):
        self.assertEqual(clean_words("Hello, world!"), ["hello", "world"])

    def test_word_lengths(self):
        self.assertEqual(word_lengths("Hi there"), {"hi": 2, "there": 5})

    def test_circle_area(self):
        self.assertEqual(circle_area(2), 12.57)


if __name__ == "__main__":
    unittest.main()
