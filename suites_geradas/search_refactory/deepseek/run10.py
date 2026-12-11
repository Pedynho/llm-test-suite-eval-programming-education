import pytest
from codigo.alvo import search


def test_search_empty_sequence_returns_zero():
    assert search(5, []) == 0


def test_search_single_element_equal():
    assert search(3, [3]) == 0


def test_search_single_element_greater_than():
    assert search(5, [3]) == 1


def test_search_single_element_less_than():
    assert search(1, [3]) == 0


def test_search_returns_first_index_where_x_less_or_equal():
    assert search(3, [1, 2, 5, 7]) == 2


def test_search_x_equal_to_element():
    assert search(5, [1, 3, 5, 7]) == 2


def test_search_x_smaller_than_all_returns_zero():
    assert search(0, [1, 2, 3]) == 0


def test_search_x_greater_than_all_returns_len():
    assert search(100, [1, 2, 3]) == 3


def test_search_x_equal_to_first_element():
    assert search(1, [1, 2, 3]) == 0


def test_search_x_equal_to_last_element():
    assert search(9, [1, 2, 9]) == 2


def test_search_with_duplicates_returns_first_position():
    assert search(2, [1, 2, 2, 2, 3]) == 1


def test_search_large_list():
    seq = list(range(0, 100, 2))
    assert search(50, seq) == 25


def test_search_negative_numbers():
    assert search(-3, [-5, -4, -3, -2]) == 2


def test_search_returns_len_for_sequence_of_len_one_greater():
    assert search(10, [1]) == 1


def test_search_sequence_not_modified():
    seq = [1, 3, 5, 7]
    original = list(seq)
    search(4, seq)
    assert seq == original


def test_search_float_values():
    assert search(2.5, [1.0, 2.0, 3.0]) == 2


def test_search_x_equals_element_in_long_sequence():
    seq = list(range(10))
    assert search(7, seq) == 7


def test_search_multiple_sorted_sequence():
    assert search(6, [1, 2, 3, 4, 5, 7, 8]) == 5
