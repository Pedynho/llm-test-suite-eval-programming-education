import pytest
from codigo.alvo import remove_extras


def test_returns_empty_list_for_empty_input():
    assert remove_extras([]) == []


def test_single_element_list_unchanged():
    assert remove_extras([1]) == [1]


def test_removes_duplicate_of_single_repeated_element():
    assert remove_extras([1, 1, 1, 1]) == [1]


def test_example_from_statement():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_preserves_order_of_first_occurrences():
    assert remove_extras([3, 1, 2, 1, 3, 2]) == [3, 1, 2]


def test_list_with_no_duplicates_returned_unchanged():
    assert remove_extras([4, 5, 6, 7]) == [4, 5, 6, 7]


def test_all_elements_identical():
    assert remove_extras([9, 9, 9, 9, 9]) == [9]


def test_strings_as_elements():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_mixed_types_elements():
    assert remove_extras([1, "1", 1, "1", 2]) == [1, "1", 2]


def test_does_not_modify_input_list():
    original = [5, 2, 1, 2, 3]
    snapshot = list(original)
    remove_extras(original)
    assert original == snapshot


def test_returns_new_list_object():
    original = [1, 2, 3]
    result = remove_extras(original)
    assert result is not original


def test_negative_numbers_and_zero():
    assert remove_extras([0, -1, 0, -1, 2, -1]) == [0, -1, 2]


def test_duplicates_at_beginning_and_end():
    assert remove_extras([1, 1, 2, 3, 3]) == [1, 2, 3]


def test_large_list_with_many_duplicates():
    lst = list(range(50)) * 4
    assert remove_extras(lst) == list(range(50))


def test_boolean_elements_are_distinct_from_ints():
    result = remove_extras([True, 1, False, 0, True])
    assert result == [True, False]


def test_nested_lists_are_deduplicated():
    assert remove_extras([[1, 2], [1, 2], [3, 4]]) == [[1, 2], [3, 4]]
