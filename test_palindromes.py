import unittest
from parameterized import parameterized
from palindromes import solve

class TestSolve(unittest.TestCase):

    @parameterized.expand([
        ("empty_list", [], []),
        ("single_palindrome", ["madam"], ["madam"]),
        ("multiple_palindromes", ["racecar", "hello", "level"], ["racecar", "level"]),
        ("with_spaces", ["nurses run", "python", "madam im adam"], ["nurses run", "madam im adam"]),
        ("non_palindromes", ["hello", "world"], []),
        ("case_sensitive", ["Madam", "mAdaM"], []),
    ])
    def test_solve(self, _, input_phrases, expected):
        self.assertEqual(solve(input_phrases), expected)

if __name__ == "__main__":
    unittest.main()