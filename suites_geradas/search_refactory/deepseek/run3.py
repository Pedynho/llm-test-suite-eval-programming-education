from codigo.alvo import search
import pytest


def test_element_found_in_middle():
    assert search(5, [1, 3, 5, 7, 9]) == 2


def test_element_found_at_first_position():
    assert search(1, [1, 3, 5, 7, 9]) == 0


def test_element_found_at_last_position():
    assert search(9, [1, 3, 5, 7, 9]) == 4


def test_element_smaller_than_all_returns_zero():
    assert search(0, [1, 3, 5, 7, 9]) == 0


def test_element_larger_than_all_returns_length():
    assert search(10, [1, 3, 5, 7, 9]) == 5


def test_element_not_present_returns_first_greater_index():
    assert search(4, [1, 3, 5, 7, 9]) == 2


def test_element_equal_to_first_returns_zero():
    assert search(1, [1, 3, 5]) == 0


def test_element_equal_to_last_returns_last_index():
    assert search(5, [1, 3, 5]) == 2


def test_empty_sequence_returns_zero():
    assert search(5, []) == 0


def test_single_element_sequence_equal_returns_zero():
    assert search(5, [5]) == 0


def test_single_element_sequence_less_returns_zero():
    assert search(3, [5]) == 0


def test_single_element_sequence_greater_returns_one():
    assert search(7, [5]) == 1


def test_duplicate_elements_returns_first_occurrence():
    assert search(3, [1, 3, 3, 3, 5]) == 1


def test_negative_numbers():
    assert search(-5, [-10, -5, 0, 5]) == 1


def test_negative_numbers_all_greater():
    assert search(-20, [-10, -5, 0, 5]) == 0


def test_negative_numbers_all_smaller():
    assert search(100, [-10, -5, 0, 5]) == 4


def test_sequence_already_sorted_with_target_between():
    assert search(2, [1, 3, 4, 5]) == 1


def test_large_sequence():
    seq = list(range(0, 1000, 2))
    assert search(500, seq) == 250


def test_large_sequence_target_not_present():
    seq = list(range(0, 1000, 2))
    assert search(501, seq) == 251


def test_large_sequence_target_larger_than_all():
    seq = list(range(0, 1000, 2))
    assert search(2000, seq) == len(seq)


def test_returns_integer():
    result = search(5, [1, 3, 5, 7])
    assert isinstance(result, int)


def test_floats_in_sequence():
    assert search(2.5, [1.0, 2.0, 3.0, 4.0]) == 2


def test_float_target_not_present():
    assert search(2.5, [1.0, 2.0, 2.4, 2.6]) == 3
