import pytest

from codigo.alvo import search


def test_search_empty_list_returns_zero():
    assert search(5, []) == 0


def test_search_empty_tuple_returns_zero():
    assert search(5, ()) == 0


def test_search_value_smaller_than_all_returns_zero():
    assert search(-5, (1, 5, 10)) == 0


def test_search_value_larger_than_all_returns_length():
    assert search(42, (-5, 1, 3, 5, 7, 10)) == 6


def test_search_value_in_middle_tuple():
    assert search(4, (-5, 1, 3, 5, 7, 10)) == 3


def test_search_value_in_middle_list():
    assert search(4, [-5, 1, 3, 5, 7, 10]) == 3


def test_search_value_equal_to_existing_element_returns_its_index():
    assert search(5, (-5, 1, 3, 5, 7, 10)) == 3


def test_search_value_equal_to_first_element_returns_zero():
    assert search(-5, (-5, 1, 3, 5, 7, 10)) == 0


def test_search_value_equal_to_last_element_returns_last_index():
    assert search(10, (-5, 1, 3, 5, 7, 10)) == 5


def test_search_value_between_first_and_second():
    assert search(-1, (-5, 1, 3, 5, 7, 10)) == 1


def test_search_value_between_last_two():
    assert search(8, (-5, 1, 3, 5, 7, 10)) == 5


def test_search_with_duplicates_returns_first_occurrence():
    assert search(3, [1, 3, 3, 3, 7]) == 1


def test_search_all_equal_elements():
    assert search(2, [2, 2, 2, 2]) == 0


def test_search_single_element_smaller():
    assert search(0, [1]) == 0


def test_search_single_element_equal():
    assert search(1, [1]) == 0


def test_search_single_element_larger():
    assert search(2, [1]) == 1


def test_search_with_floats():
    assert search(2.5, [1.0, 2.0, 3.0, 4.0]) == 2


def test_search_with_negative_numbers():
    assert search(-3, [-10, -7, -4, -2, 0]) == 3


def test_search_returns_int():
    resultado = search(4, (1, 2, 3, 5))
    assert isinstance(resultado, int)
    assert resultado == 3


def test_search_does_not_modify_list():
    seq = [1, 3, 5, 7]
    copia = list(seq)
    search(4, seq)
    assert seq == copia


@pytest.mark.parametrize(
    "x, seq, esperado",
    [
        (0, [1, 2, 3], 0),
        (1, [1, 2, 3], 0),
        (2, [1, 2, 3], 1),
        (3, [1, 2, 3], 2),
        (4, [1, 2, 3], 3),
        (6, (1, 3, 5, 7, 9), 3),
        (100, list(range(0, 200, 2)), 50),
        (101, list(range(0, 200, 2)), 51),
    ],
)
def test_search_parametrized_cases(x, seq, esperado):
    assert search(x, seq) == esperado


def test_search_matches_bisect_left_on_many_cases():
    import bisect
    seq = [-8, -3, 0, 0, 2, 5, 5, 9, 14]
    for x in range(-12, 18):
        assert search(x, seq) == bisect.bisect_left(seq, x)
