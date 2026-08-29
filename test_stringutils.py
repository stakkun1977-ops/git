import unittest

from stringutils import is_palindrome, count_vowels


class TestIsPalindrome(unittest.TestCase):
    def test_simple_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))

    def test_palindrome_with_spaces_and_case(self):
        self.assertTrue(is_palindrome("Race car"))

    def test_not_a_palindrome(self):
        self.assertFalse(is_palindrome("hello"))


class TestCountVowels(unittest.TestCase):
    def test_counts_vowels(self):
        self.assertEqual(count_vowels("Hello World"), 3)


if __name__ == "__main__":
    unittest.main()
