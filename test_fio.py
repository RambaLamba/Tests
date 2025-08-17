import unittest
from parameterized import parameterized
from fio import fio


class TestFio(unittest.TestCase):
    @parameterized.expand([
        ("russian_names", ["Иванов", "Петр", "Сергеевич"], "ИПС"),
        ("english_names", ["Smith", "John", "William"], "SJW"),
        ("mixed_names", ["Петров", "John", "Сидорович"], "ПJС"),
        ("single_letters", ["А", "Б", "В"], "АБВ"),
    ])
    def test_valid_cases(self, _, initials, expected):
        self.assertEqual(fio(initials), expected)

    @parameterized.expand([
        ("empty_list", [], IndexError),
        ("short_list", ["Иванов"], IndexError),
        ("long_list", ["A", "B", "C", "D"], IndexError),
        ("empty_first", ["", "Иван", "Петрович"], IndexError),
        ("empty_middle", ["Иванов", "", "Сергеевич"], IndexError),
        ("empty_last", ["Иванов", "Петр", ""], IndexError),
        ("all_empty", ["", "", ""], IndexError),
    ])
    def test_invalid_cases(self, _, initials, expected_exception):
        with self.assertRaises(expected_exception):
            fio(initials)


if __name__ == '__main__':
    unittest.main()