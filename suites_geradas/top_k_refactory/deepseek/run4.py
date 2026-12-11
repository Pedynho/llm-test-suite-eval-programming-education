import pytest

from codigo.alvo import top_k


def test_top_k_returns_top_three_descending():
    assert top_k([1, 5, 3, 9, 2, 7], 3) == [9, 7, 5]


def test_top_k_single_element():
    assert top_k([42], 1) == [42]


def test_top_k_k_equals_length():
    assert top_k([3, 1, 4, 1, 5, 9, 2, 6], 8) == [9, 6, 5, 4, 3, 2, 1, 1]


def test_top_k_with_duplicates():
    assert top_k([2, 2, 3, 3, 3, 1], 4) == [3, 3, 3, 2]


def test_top_k_all_same_values():
    assert top_k([5, 5, 5, 5], 3) == [5, 5, 5]


def test_top_k_with_negative_numbers():
    assert top_k([-1, -5, -3, -9, -2], 2) == [-1, -2]


def test_top_k_mixed_positive_and_negative():
    assert top_k([-10, 0, 5, -3, 8, 1], 3) == [8, 5, 1]


def test_top_k_sorted_ascending_input():
    assert top_k([1, 2, 3, 4, 5], 2) == [5, 4]


def test_top_k_sorted_descending_input():
    assert top_k([5, 4, 3, 2, 1], 3) == [5, 4, 3]


def test_top_k_two_elements():
    assert top_k([10, 20], 1) == [20]


def test_top_k_result_is_list():
    result = top_k([7, 2, 9], 2)
    assert isinstance(result, list)


def test_top_k_result_length_matches_k():
    result = top_k([7, 2, 9, 4, 1], 3)
    assert len(result) == 3


def test_top_k_does_not_mutate_original_input():
    original = [4, 1, 7, 2, 9]
    top_k(list(original), 2)
    assert original == [4, 1, 7, 2, 9]


def test_top_k_does_not_use_sort_or_sorted():
    import codigo.alvo as alvo
    import inspect
    source = inspect.getsource(alvo.top_k)
    assert ".sort(" not in source
    assert "sorted(" not in source
