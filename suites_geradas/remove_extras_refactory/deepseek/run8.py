import pytest
from codigo.alvo import remove_extras


def test_empty_list_returns_empty_list():
    assert remove_extras([]) == []


def test_single_element_list_unchanged():
    assert remove_extras([42]) == [42]


def test_all_unique_elements_unchanged():
    assert remove_extras([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_example_from_prompt():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_all_same_elements():
    assert remove_extras([7, 7, 7, 7]) == [7]


def test_preserves_order_of_first_occurrence():
    assert remove_extras([3, 1, 3, 2, 1, 2]) == [3, 1, 2]


def test_duplicates_at_end():
    assert remove_extras([1, 2, 3, 1, 2, 3]) == [1, 2, 3]


def test_duplicates_at_beginning():
    assert remove_extras([9, 9, 1, 2, 3]) == [9, 1, 2, 3]


def test_returns_new_list_not_same_object():
    original = [1, 2, 1, 3]
    result = remove_extras(original)
    assert result is not original


def test_does_not_modify_input_list():
    original = [1, 2, 1, 3, 2]
    snapshot = list(original)
    remove_extras(original)
    assert original == snapshot


def test_strings_in_list():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_mixed_types_in_list():
    assert remove_extras([1, "a", 1, "b", "a", 2]) == [1, "a", "b", 2]


def test_negative_numbers():
    assert remove_extras([-1, -2, -1, -3, -2]) == [-1, -2, -3]


def test_long_list_with_many_duplicates():
    lst = [i % 5 for i in range(50)]
    assert remove_extras(lst) == [0, 1, 2, 3, 4]


def test_returns_list_type():
    assert isinstance(remove_extras([1, 1, 2]), list)
