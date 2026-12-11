import pytest
from codigo.alvo import remove_extras


def test_remove_extras_empty_list():
    assert remove_extras([]) == []


def test_remove_extras_single_element():
    assert remove_extras([1]) == [1]


def test_remove_extras_all_unique():
    assert remove_extras([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_remove_extras_all_same():
    assert remove_extras([7, 7, 7, 7]) == [7]


def test_remove_extras_example_from_statement():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_remove_extras_preserves_order():
    assert remove_extras([3, 1, 3, 2, 1, 4, 2]) == [3, 1, 2, 4]


def test_remove_extras_with_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_remove_extras_with_mixed_types():
    assert remove_extras([1, "a", 1, "a", 2]) == [1, "a", 2]


def test_remove_extras_with_nested_lists():
    assert remove_extras([[1, 2], [1, 2], [3]]) == [[1, 2], [3]]


def test_remove_extras_returns_new_list():
    original = [1, 2, 1, 3]
    result = remove_extras(original)
    assert result == [1, 2, 3]
    assert result is not original


def test_remove_extras_does_not_mutate_input():
    original = [1, 2, 1, 3]
    original_copy = original.copy()
    remove_extras(original)
    assert original == original_copy


def test_remove_extras_with_duplicates_at_ends():
    assert remove_extras([1, 2, 3, 2, 1]) == [1, 2, 3]


def test_remove_extras_with_none_values():
    assert remove_extras([None, None, 1, None]) == [None, 1]


def test_remove_extras_with_booleans():
    assert remove_extras([True, False, True, False]) == [True, False]
