"""Sorting API for numeric lists."""

from numbers import Real


def sort_numbers(numbers):
    """Return a sorted copy of a numeric list using quicksort."""
    if not isinstance(numbers, list):
        raise TypeError("numbers must be a list")

    for value in numbers:
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError("numbers must contain only numeric values")

    return _quick_sort(numbers)


def _quick_sort(values):
    if len(values) <= 1:
        return values[:]

    pivot = values[len(values) // 2]
    lower = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    higher = [value for value in values if value > pivot]

    return _quick_sort(lower) + equal + _quick_sort(higher)
