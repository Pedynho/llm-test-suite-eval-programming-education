import pytest
from codigo.alvo import remove_extras


def test_returns_new_list_object():
    original = [1, 2, 3]
    result = remove_extras(original)
    assert result == [1, 2, 3]
    assert result is not original


def test_does_not_mutate_input():
    original = [5, 2, 1, 2, 3]
    original_copy = list(original)
    remove_extras(original)
    assert original == original_copy


def test_example_from_statement():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_empty_list():
    assert remove_extras([]) == []


def test_single_element():
    assert remove_extras([7]) == [7]


def test_all_duplicates():
    assert remove_extras([4, 4, 4, 4]) == [4]


def test_no_duplicates():
    assert remove_extras([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_preserves_first_occurrence_order():
    assert remove_extras([3, 1, 3, 2, 1, 2, 3]) == [3, 1, 2]


def test_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_mixed_types():
    assert remove_extras([1, "1", 1, "1", 2]) == [1, "1", 2]


def test_booleans_and_ints():
    assert remove_extras([True, 1, False, 0, True]) == [True, 1, False, 0]


def test_negative_numbers():
    assert remove_extras([-1, -1, 0, -1, 0]) == [-1, 0]


def test_nested_lists():
    assert remove_extras([[1], [1], [2], [1]]) == [[1], [2]]


def test_none_values():
    assert remove_extras([None, None, 1, None]) == [None, 1]


def test_large_list_with_many_duplicates():
    lst = [i % 50 for i in range(500)]
    expected = list(range(50))
    assert remove_extras(lst) == expected


def test_returns_list_type():
    result = remove_extras((1, 2, 2, 3))
    assert isinstance(result, list)
    assert result == [1, 2, 3]
