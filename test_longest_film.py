import unittest
from longest_film import longest_film

class TestLongestFilm(unittest.TestCase):
    def setUp(self):
        self.test_cases = [
            ("all_equal_length", ("aaa", "bbb", "ccc"), "aaa"),
            ("one_longest", ("Inception", "Matrix", "Joker"), "Inception"),
            ("with_spaces", ("The Godfather", "Pulp Fiction", "Fight Club"), "The Godfather"),
            ("empty_strings", ("", "a", "bb"), "bb"),
            ("unicode_russian", ("Привет", "Hello", "Hi"), "Привет"),
            ("mixed_lengths", ("A", "BB", "CCC"), "CCC"),
            ("equal_length_different", ("Cat", "Dog", "Cow"), "Cat"),
        ]

    def test_longest_film(self):
        for name, films, expected in self.test_cases:
            with self.subTest(name=name):
                film1, film2, film3 = films
                result = longest_film(film1, film2, film3)
                self.assertEqual(result, expected, f"Failed test: {name}")

if __name__ == "__main__":
    unittest.main()