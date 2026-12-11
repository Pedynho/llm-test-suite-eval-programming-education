import pytest
from codigo.alvo import top_k


def test_top_k_returns_k_elements():
    assert len(top_k([1, 2, 3, 4, 5], 3)) == 3


def test_top_k_returns_greatest_values_descending():
    assert top_k([1, 2, 3, 4, 5], 3) == [5, 4, 3]


def test_top_k_single_element():
    assert top_k([7], 1) == [7]


def test_top_k_all_elements():
    assert top_k([3, 1, 2], 3) == [3, 2, 1]


def test_top_k_with_duplicates():
    assert top_k([5, 5, 3, 3, 1], 2) == [5, 5]


def test_top_k_with_negatives():
    assert top_k([-1, -5, -3, -2, -4], 2) == [-1, -2]


def test_top_k_mixed_values():
    assert top_k([0, -10, 10, 5, -5], 3) == [10, 5, 0]


def test_top_k_unsorted_input():
    assert top_k([42, 7, 99, 13, 55], 2) == [99, 55]


def test_top_k_k_equals_one():
    assert top_k([8, 3, 9, 1], 1) == [9]


def test_top_k_result_is_list():
    assert isinstance(top_k([1, 2, 3], 2), list)
