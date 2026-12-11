import pytest
from codigo.alvo import top_k


def test_top_k_returns_list_of_length_k():
    result = top_k([1, 2, 3, 4, 5], 3)
    assert isinstance(result, list)
    assert len(result) == 3


def test_top_k_basic_case():
    assert top_k([1, 2, 3, 4, 5], 3) == [5, 4, 3]


def test_top_k_descending_order():
    result = top_k([10, 50, 20, 90, 30, 70], 4)
    assert result == sorted([10, 50, 20, 90, 30, 70], reverse=True)[:4]


def test_top_k_k_equals_one():
    assert top_k([3, 7, 1, 9, 4], 1) == [9]


def test_top_k_k_equals_length():
    lst = [5, 2, 8, 1, 9]
    assert top_k(lst, len(lst)) == [9, 8, 5, 2, 1]


def test_top_k_with_duplicates():
    assert top_k([5, 5, 3, 3, 1, 1], 3) == [5, 5, 3]


def test_top_k_with_negative_numbers():
    assert top_k([-5, -1, -3, -2, -4], 2) == [-1, -2]


def test_top_k_mixed_positives_and_negatives():
    assert top_k([3, -7, 1, 9, -4, 0], 3) == [9, 3, 1]


def test_top_k_with_zeros():
    assert top_k([0, 0, 0, 5, 2], 3) == [5, 2, 0]


def test_top_k_all_equal_elements():
    assert top_k([7, 7, 7, 7], 2) == [7, 7]


def test_top_k_k_equals_zero():
    assert top_k([1, 2, 3], 0) == []


def test_top_k_single_element_list():
    assert top_k([42], 1) == [42]


def test_top_k_does_not_mutate_original_list():
    lst = [4, 2, 8, 6]
    original = lst.copy()
    top_k(lst, 2)
    assert lst == original


def test_top_k_result_is_subset_sorted_descending():
    lst = [17, 3, 88, 42, 5, 91, 64, 23]
    k = 5
    result = top_k(lst, k)
    assert result == sorted(lst, reverse=True)[:k]
    for i in range(len(result) - 1):
        assert result[i] >= result[i + 1]


def test_top_k_large_values():
    lst = [10**9, 10**6, 10**12, 10**3, 10**15]
    assert top_k(lst, 2) == [10**15, 10**12]
