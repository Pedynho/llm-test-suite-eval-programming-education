import pytest
from codigo.alvo import top_k


def test_top_k_returns_k_largest_in_descending_order():
    assert top_k([1, 2, 3, 4, 5], 3) == [5, 4, 3]


def test_top_k_k_equals_length_returns_all_sorted_descending():
    assert top_k([10, 20, 30], 3) == [30, 20, 10]


def test_top_k_k_equals_one_returns_max():
    assert top_k([4, 9, 2, 7], 1) == [9]


def test_top_k_with_duplicates():
    assert top_k([5, 5, 3, 5, 1], 3) == [5, 5, 5]


def test_top_k_with_negative_numbers():
    assert top_k([-1, -5, -3, -2, -4], 2) == [-1, -2]


def test_top_k_mixed_positives_and_negatives():
    assert top_k([-10, 0, 5, -3, 8, 2], 3) == [8, 5, 2]


def test_top_k_single_element_list():
    assert top_k([42], 1) == [42]


def test_top_k_all_equal_values():
    assert top_k([7, 7, 7, 7], 2) == [7, 7]


def test_top_k_large_list():
    lst = list(range(100, 0, -1))
    assert top_k(lst, 5) == [100, 99, 98, 97, 96]


def test_top_k_k_zero_returns_empty_list():
    assert top_k([1, 2, 3], 0) == []


def test_top_k_unsorted_input():
    assert top_k([3, 1, 4, 1, 5, 9, 2, 6], 4) == [9, 6, 5, 4]


def test_top_k_result_length():
    result = top_k([1, 2, 3, 4, 5, 6], 4)
    assert len(result) == 4


def test_top_k_result_is_descending():
    result = top_k([12, 4, 56, 7, 89, 1, 33], 5)
    assert result == sorted(result, reverse=True)
