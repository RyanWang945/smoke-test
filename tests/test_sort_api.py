import unittest

from sort_api import sort_numbers


class SortNumbersTests(unittest.TestCase):
    def test_sorts_numbers_with_duplicates_and_negatives(self):
        self.assertEqual(sort_numbers([3, -1, 2, 3, 0]), [-1, 0, 2, 3, 3])

    def test_sorts_float_values(self):
        self.assertEqual(sort_numbers([2.5, 1, -0.5]), [-0.5, 1, 2.5])

    def test_returns_new_list_without_mutating_input(self):
        values = [4, 1, 3]

        sorted_values = sort_numbers(values)

        self.assertEqual(sorted_values, [1, 3, 4])
        self.assertEqual(values, [4, 1, 3])
        self.assertIsNot(sorted_values, values)

    def test_rejects_non_list_input(self):
        with self.assertRaises(TypeError):
            sort_numbers((3, 1, 2))

    def test_rejects_non_numeric_values(self):
        with self.assertRaises(TypeError):
            sort_numbers([3, "1", 2])


if __name__ == "__main__":
    unittest.main()
