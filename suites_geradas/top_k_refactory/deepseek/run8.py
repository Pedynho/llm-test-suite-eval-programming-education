import pytest
from codigo.alvo import top_k


def test_top_k_basic_example():
    assert top_k([5, 1, 9, 3, 7], 3) == [9, 7, 5]


def test_top_k_k_equals_one():
    assert top_k([4, 8, 2, 10, 6], 1) == [10]


def test_top_k_k_equals_length():
    assert top_k([3, 1, 2], 3) == [3, 2, 1]


def test_top_k_already_sorted_descending():
    assert top_k([9, 7, 5, 3, 1], 3) == [9, 7, 5]


def test_top_k_already_sorted_ascending():
    assert top_k([1, 3, 5, 7, 9], 4) == [9, 7, 5, 3]


def test_top_k_with_duplicates():
    assert top_k([5, 5, 5, 1, 1], 3) == [5, 5, 5]


def test_top_k_with_duplicates_and_k_below_count():
    assert top_k([2, 2, 3, 3, 1], 3) == [3, 3, 2]


def test_top_k_with_negatives():
    assert top_k([-1, -5, -3, -2, -4], 2) == [-1, -2]


def test_top_k_mixed_signs():
    assert top_k([-10, 5, 0, -3, 8], 3) == [8, 5, 0]


def test_top_k_with_zeros():
    assert top_k([0, 0, 0, 1], 2) == [1, 0]


def test_top_k_single_element():
    assert top_k([42], 1) == [42]


def test_top_k_returns_list():
    result = top_k([1, 2, 3], 2)
    assert isinstance(result, list)


def test_top_k_returns_sorted_descending():
    result = top_k([4, 1, 7, 3, 9, 2, 8], 5)
    assert result == sorted(result, reverse=True)


def test_top_k_does_not_use_builtin_sort():
    import inspect
    import codigo.alvo as mod
    source = inspect.getsource(mod.top_k)
    assert ".sort(" not in source
    assert "sorted(" not in source


def test_top_k_large_input():
    lst = list(range(1000, 0, -1))
    assert top_k(lst, 5) == [1000, 999, 998, 997, 996]
