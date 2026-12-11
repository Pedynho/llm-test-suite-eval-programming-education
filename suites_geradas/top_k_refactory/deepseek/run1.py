import pytest
from codigo.alvo import top_k


def test_basic_example():
    assert top_k([1, 2, 3, 4, 5], 3) == [5, 4, 3]


def test_k_equals_length():
    assert top_k([3, 1, 2], 3) == [3, 2, 1]


def test_k_equals_one():
    assert top_k([7, 2, 9, 4], 1) == [9]


def test_single_element_list():
    assert top_k([42], 1) == [42]


def test_descending_input():
    assert top_k([5, 4, 3, 2, 1], 2) == [5, 4]


def test_ascending_input():
    assert top_k([1, 2, 3, 4, 5], 5) == [5, 4, 3, 2, 1]


def test_with_duplicates():
    assert top_k([1, 3, 3, 2, 3, 5], 3) == [5, 3, 3]


def test_with_negatives():
    assert top_k([-1, -5, -2, -4, -3], 2) == [-1, -2]


def test_mixed_negatives_and_positives():
    assert top_k([-10, 5, -3, 8, 0], 4) == [8, 5, 0, -3]


def test_with_zeros():
    assert top_k([0, 0, 1, 0], 3) == [1, 0, 0]


def test_large_values():
    assert top_k([10**9, 10**6, 10**12, 10**3], 2) == [10**12, 10**9]


def test_original_list_not_mutated():
    lst = [1, 2, 3, 4, 5]
    top_k(lst, 3)
    assert lst == [1, 2, 3, 4, 5]


def test_result_length_equals_k():
    assert len(top_k([5, 3, 1, 4, 2], 3)) == 3


def test_result_sorted_descending():
    result = top_k([2, 8, 5, 1, 9, 3, 7], 5)
    assert result == sorted(result, reverse=True)


def test_all_elements_from_input():
    lst = [4, 1, 7, 2, 9]
    result = top_k(lst, 3)
    for x in result:
        assert x in lst


def test_larger_list():
    lst = list(range(100))
    assert top_k(lst, 5) == [99, 98, 97, 96, 95]
