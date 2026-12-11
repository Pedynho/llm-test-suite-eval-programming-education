import pytest
from codigo.alvo import search


def test_empty_sequence():
    assert search(5, []) == 0


def test_empty_sequence_any_value():
    assert search(-10, []) == 0


def test_single_element_insert_before():
    assert search(1, [5]) == 0


def test_single_element_insert_equal():
    assert search(5, [5]) == 0


def test_single_element_insert_after():
    assert search(10, [5]) == 1


def test_middle_position():
    assert search(3, [1, 2, 4, 5]) == 2


def test_before_first_element():
    assert search(0, [1, 2, 3, 4]) == 0


def test_after_last_element():
    assert search(10, [1, 2, 3, 4]) == 4


def test_equal_to_first_element():
    assert search(1, [1, 2, 3, 4]) == 0


def test_equal_to_last_element():
    assert search(4, [1, 2, 3, 4]) == 3


def test_equal_to_middle_element():
    assert search(2, [1, 2, 3, 4]) == 1


def test_duplicate_elements_returns_first():
    assert search(2, [1, 2, 2, 3]) == 1


def test_all_equal_elements():
    assert search(2, [2, 2, 2, 2]) == 0


def test_negative_numbers():
    assert search(-3, [-5, -4, -2, -1]) == 2


def test_mixed_negative_positive():
    assert search(0, [-3, -1, 1, 3]) == 2


def test_large_sequence():
    seq = list(range(100))
    assert search(50, seq) == 50


def test_large_sequence_after_all():
    seq = list(range(100))
    assert search(200, seq) == 100


def test_float_values():
    assert search(2.5, [1.0, 2.0, 3.0]) == 2


def test_float_equal_element():
    assert search(2.0, [1.0, 2.0, 3.0]) == 1


def test_strings():
    assert search("c", ["a", "b", "d", "e"]) == 2


def test_strings_equal():
    assert search("b", ["a", "b", "c"]) == 1


def test_result_index_within_bounds():
    seq = [10, 20, 30]
    result = search(25, seq)
    assert 0 <= result <= len(seq)
