import pytest
from codigo.alvo import search


def test_empty_sequence_returns_zero():
    assert search(5, []) == 0


def test_x_smaller_than_all_returns_zero():
    assert search(1, [3, 4, 5]) == 0


def test_x_larger_than_all_returns_length():
    assert search(10, [1, 2, 3]) == 1


def test_x_equal_to_first_element_returns_zero():
    assert search(3, [3, 4, 5]) == 0


def test_x_equal_to_middle_element_returns_index():
    assert search(4, [3, 4, 5]) == 1


def test_x_equal_to_last_element_returns_last_index():
    assert search(5, [3, 4, 5]) == 2


def test_x_between_elements_returns_correct_index():
    assert search(4, [1, 2, 3, 5, 6]) == 3


def test_x_between_first_and_second():
    assert search(2, [1, 3, 5]) == 1


def test_single_element_equal():
    assert search(7, [7]) == 0


def test_single_element_smaller():
    assert search(0, [5]) == 0


def test_single_element_larger():
    assert search(10, [5]) == 1


def test_duplicates_returns_first_matching_index():
    assert search(3, [1, 3, 3, 3, 5]) == 1


def test_duplicates_x_equal_returns_first_occurrence():
    assert search(5, [1, 5, 5, 5]) == 1


def test_negative_numbers():
    assert search(-2, [-5, -3, -1, 0]) == 2


def test_all_negative_x_smaller():
    assert search(-100, [-5, -3, -1]) == 0


def test_all_negative_x_larger():
    assert search(100, [-5, -3, -1]) == 3


def test_list_of_strings():
    assert search("c", ["a", "b", "d", "e"]) == 2


def test_list_of_strings_equal():
    assert search("b", ["a", "b", "c"]) == 1


def test_x_larger_returns_length_of_long_list():
    assert search(1000, list(range(100))) == 100


def test_x_equal_last_of_long_list():
    assert search(99, list(range(100))) == 99
