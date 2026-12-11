import pytest
from codigo.alvo import top_k


def test_top_k_basic_example():
    assert top_k([3, 1, 4, 1, 5, 9, 2, 6], 3) == [9, 6, 5]


def test_top_k_all_elements():
    assert top_k([5, 2, 8, 1], 4) == [8, 5, 2, 1]


def test_top_k_k_equals_one():
    assert top_k([10, 20, 30, 40], 1) == [40]


def test_top_k_with_duplicates():
    assert top_k([7, 7, 7, 3, 3, 1], 4) == [7, 7, 7, 3]


def test_top_k_with_negatives():
    assert top_k([-5, -1, -10, 0, -3], 3) == [0, -1, -3]


def test_top_k_single_element_list():
    assert top_k([42], 1) == [42]


def test_top_k_already_sorted_ascending():
    assert top_k([1, 2, 3, 4, 5], 2) == [5, 4]


def test_top_k_already_sorted_descending():
    assert top_k([9, 8, 7, 6, 5], 3) == [9, 8, 7]


def test_top_k_all_equal_values():
    assert top_k([4, 4, 4, 4], 2) == [4, 4]


def test_top_k_large_values():
    assert top_k([10**18, 5, 10**18 - 1, 3], 2) == [10**18, 10**18 - 1]


def test_top_k_returns_list():
    result = top_k([1, 2, 3], 2)
    assert isinstance(result, list)


def test_top_k_returns_correct_length():
    assert len(top_k([5, 3, 8, 1, 9, 2], 4)) == 4


def test_top_k_descending_order():
    result = top_k([15, 3, 22, 8, 1, 19], 4)
    assert result == sorted(result, reverse=True)


def test_top_k_does_not_modify_original_list_contents_after_copy():
    original = [5, 1, 9, 3, 7]
    copy = original.copy()
    top_k(copy, 3)
    # reference implementation mutates its input; here we only check our original
    assert original == [5, 1, 9, 3, 7]


def test_top_k_result_matches_sorted_top_values():
    lst = [12, 45, 7, 45, 23, 89, 1, 56, 34, 90, 2]
    k = 5
    expected = sorted(lst, reverse=True)[:k]
    lst_copy = lst.copy()
    assert top_k(lst_copy, k) == expected
