import pytest
from codigo.alvo import search


def test_element_present_at_beginning():
    assert search(1, [1, 2, 3, 4, 5]) == 0


def test_element_present_in_middle():
    assert search(3, [1, 2, 3, 4, 5]) == 2


def test_element_present_at_end():
    assert search(5, [1, 2, 3, 4, 5]) == 4


def test_element_smaller_than_all_returns_zero():
    assert search(0, [1, 2, 3, 4, 5]) == 0


def test_element_larger_than_all_returns_length():
    assert search(10, [1, 2, 3, 4, 5]) == 5


def test_empty_sequence_returns_zero():
    assert search(5, []) == 0


def test_single_element_match():
    assert search(3, [3]) == 0


def test_single_element_smaller_than_target():
    assert search(5, [3]) == 1


def test_single_element_larger_than_target():
    assert search(1, [3]) == 0


def test_element_not_present_insertion_position():
    assert search(4, [1, 2, 3, 5, 6]) == 3


def test_element_equal_to_first_of_duplicates():
    assert search(2, [1, 2, 2, 2, 3]) == 1


def test_negative_numbers():
    assert search(-3, [-5, -4, -3, -2, -1]) == 2


def test_negative_numbers_below_range():
    assert search(-10, [-5, -4, -3]) == 0


def test_negative_numbers_above_range():
    assert search(0, [-5, -4, -3]) == 3


def test_mixed_negative_and_positive():
    assert search(0, [-3, -1, 1, 3]) == 2


def test_floats():
    assert search(2.5, [1.0, 2.0, 3.0, 4.0]) == 2


def test_float_exact_match():
    assert search(2.0, [1.0, 2.0, 3.0]) == 1


def test_returns_first_index_of_range():
    assert search(50, [10, 20, 30, 40, 60, 70]) == 4


def test_duplicates_first_occurrence_returned():
    assert search(5, [5, 5, 5, 5]) == 0


def test_long_sequence():
    seq = list(range(0, 1000, 2))
    assert search(500, seq) == 250


def test_element_equals_to_multiple_equal_returns_first():
    seq = [1, 2, 3, 3, 3, 4, 5]
    assert search(3, seq) == 2
