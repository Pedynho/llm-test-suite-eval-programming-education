import pytest
from codigo.alvo import search


def test_empty_sequence_returns_zero():
    assert search(5, []) == 0


def test_single_element_smaller_x_returns_one():
    assert search(10, [5]) == 1


def test_single_element_greater_x_returns_zero():
    assert search(3, [5]) == 0


def test_single_element_equal_x_returns_zero():
    assert search(5, [5]) == 0


def test_insert_at_beginning():
    assert search(1, [2, 3, 4, 5]) == 0


def test_insert_in_middle():
    assert search(3, [1, 2, 4, 5]) == 2


def test_insert_at_end_when_x_larger_than_all():
    assert search(100, [1, 2, 3, 4]) == 4


def test_x_equal_to_first_element_returns_zero():
    assert search(1, [1, 2, 3]) == 0


def test_x_equal_to_middle_element_returns_its_index():
    assert search(2, [1, 2, 3]) == 1


def test_x_equal_to_last_element_returns_last_index():
    assert search(3, [1, 2, 3]) == 2


def test_x_equal_to_multiple_duplicates_returns_first():
    assert search(2, [1, 2, 2, 2, 3]) == 1


def test_x_less_than_all_returns_zero():
    assert search(-10, [0, 1, 2]) == 0


def test_x_greater_than_all_returns_len():
    assert search(1000, [0, 1, 2, 3, 4, 5]) == 6


def test_sequence_with_negatives():
    assert search(-3, [-5, -4, -2, -1]) == 2


def test_sequence_length_returned_when_x_not_found_and_larger():
    seq = [10, 20, 30, 40, 50]
    assert search(60, seq) == len(seq)


def test_large_sequence_middle_position():
    seq = list(range(0, 1000, 2))
    assert search(500, seq) == 250


def test_x_between_elements():
    seq = [10, 20, 30, 40]
    assert search(25, seq) == 2


def test_float_values():
    assert search(2.5, [1.0, 2.0, 3.0]) == 2


def test_returns_integer_type():
    result = search(5, [1, 2, 3, 4, 5, 6])
    assert isinstance(result, int)


def test_does_not_modify_sequence():
    seq = [1, 2, 3, 4, 5]
    original = seq.copy()
    search(3, seq)
    assert seq == original
