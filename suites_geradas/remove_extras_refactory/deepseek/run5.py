import pytest
from codigo.alvo import remove_extras


def test_empty_list_returns_empty_list():
    assert remove_extras([]) == []


def test_single_element_list_returns_same():
    assert remove_extras([7]) == [7]


def test_example_from_statement():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_list_without_duplicates_unchanged():
    assert remove_extras([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_all_duplicates_collapses_to_one():
    assert remove_extras([4, 4, 4, 4]) == [4]


def test_preserves_order_of_first_occurrence():
    assert remove_extras([3, 1, 3, 2, 1, 5, 2]) == [3, 1, 2, 5]


def test_duplicates_at_ends():
    assert remove_extras([1, 2, 3, 4, 1, 4]) == [1, 2, 3, 4]


def test_returns_new_list_not_same_object():
    original = [1, 2, 2, 3]
    result = remove_extras(original)
    assert result is not original


def test_original_list_not_modified():
    original = [5, 2, 1, 2, 3]
    remove_extras(original)
    assert original == [5, 2, 1, 2, 3]


def test_strings_in_list():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_mixed_types_preserved():
    assert remove_extras([1, "1", 1, "1", 2]) == [1, "1", 2]


def test_list_with_none_values():
    assert remove_extras([None, 1, None, 2, 1]) == [None, 1, 2]


def test_long_list_with_many_duplicates():
    data = [1, 2, 3] * 100
    assert remove_extras(data) == [1, 2, 3]


def test_negative_numbers():
    assert remove_extras([-1, -2, -1, -3, -2]) == [-1, -2, -3]


def test_nested_lists_as_elements():
    assert remove_extras([[1], [2], [1], [3]]) == [[1], [2], [3]]
