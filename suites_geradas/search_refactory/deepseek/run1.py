import pytest
from codigo.alvo import search


def test_search_empty_sequence_returns_zero():
    assert search(5, []) == 0


def test_search_x_smaller_than_all_elements_returns_zero():
    assert search(0, [1, 2, 3]) == 0


def test_search_x_larger_than_all_elements_returns_length():
    assert search(10, [1, 2, 3]) == 3


def test_search_x_equals_first_element_returns_zero():
    assert search(1, [1, 2, 3]) == 0


def test_search_x_equals_last_element_returns_last_index():
    assert search(3, [1, 2, 3]) == 2


def test_search_x_equals_middle_element_returns_its_index():
    assert search(2, [1, 2, 3]) == 1


def test_search_x_between_elements_returns_next_index():
    assert search(2, [1, 3, 5]) == 1


def test_search_x_between_first_and_second():
    assert search(1, [0, 2, 4]) == 1


def test_search_single_element_equal_returns_zero():
    assert search(7, [7]) == 0


def test_search_single_element_greater_returns_one():
    assert search(10, [7]) == 1


def test_search_single_element_smaller_returns_zero():
    assert search(3, [7]) == 0


def test_search_with_duplicates_returns_first_match():
    assert search(2, [1, 2, 2, 3]) == 1


def test_search_with_duplicates_x_smaller_than_dup():
    assert search(2, [2, 2, 2]) == 0


def test_search_negative_numbers():
    assert search(-1, [-5, 0, 5]) == 1


def test_search_all_negative():
    assert search(-3, [-5, -4, -2, -1]) == 2


def test_search_float_values():
    assert search(2.5, [1.0, 2.0, 3.0, 4.0]) == 2


def test_search_large_sequence():
    seq = list(range(100))
    assert search(50, seq) == 50


def test_search_x_greater_than_max_large():
    seq = list(range(100))
    assert search(1000, seq) == 100


def test_search_x_smaller_than_min_large():
    seq = list(range(1, 101))
    assert search(0, seq) == 0


def test_search_returns_int_type():
    result = search(5, [1, 2, 3])
    assert isinstance(result, int)
