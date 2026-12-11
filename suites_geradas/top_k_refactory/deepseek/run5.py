import pytest
from codigo.alvo import top_k


def test_top_k_returns_top_k_elements_descending():
    assert top_k([1, 5, 3, 9, 2], 2) == [9, 5]


def test_top_k_with_k_equal_to_length_returns_sorted_descending():
    assert top_k([4, 1, 7, 3], 4) == [7, 4, 3, 1]


def test_top_k_with_k_equal_to_one_returns_max():
    assert top_k([10, 3, 8, 1], 1) == [10]


def test_top_k_with_single_element_list():
    assert top_k([42], 1) == [42]


def test_top_k_with_duplicates():
    assert top_k([5, 1, 5, 3, 5], 3) == [5, 5, 5]


def test_top_k_with_negative_numbers():
    assert top_k([-1, -5, -3, -9, -2], 3) == [-1, -2, -3]


def test_top_k_with_mixed_positive_and_negative():
    assert top_k([-4, 0, 7, -1, 3], 3) == [7, 3, 0]


def test_top_k_with_zeros():
    assert top_k([0, 0, 0, 0], 2) == [0, 0]


def test_top_k_with_k_zero_returns_empty_list():
    assert top_k([1, 2, 3], 0) == []


def test_top_k_with_all_equal_elements():
    assert top_k([7, 7, 7, 7, 7], 3) == [7, 7, 7]


def test_top_k_preserves_descending_order_with_random_values():
    lst = [23, -7, 42, 0, 15, 88, -3, 56, 12, 100, -50, 7]
    result = top_k(list(lst), 5)
    assert result == sorted(lst, reverse=True)[:5]


def test_top_k_large_k_returns_correct_sorted_list():
    lst = [i for i in range(20, 0, -1)]
    assert top_k(list(lst), 20) == list(range(20, 0, -1))
