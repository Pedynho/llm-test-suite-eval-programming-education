import pytest
from codigo.alvo import search


def test_empty_sequence_returns_zero():
    assert search(5, []) == 0
    assert search(0, []) == 0
    assert search(-10, []) == 0


def test_single_element_equal():
    assert search(5, [5]) == 0


def test_single_element_greater():
    assert search(10, [5]) == 0


def test_single_element_less_than_element():
    assert search(1, [5]) == 1


def test_insert_at_beginning():
    assert search(0, [1, 2, 3, 4, 5]) == 0
    assert search(-100, [1, 2, 3]) == 0


def test_insert_at_end():
    assert search(10, [1, 2, 3, 4, 5]) == 5
    assert search(100, [1, 2, 3]) == 3


def test_insert_in_middle():
    assert search(3, [1, 2, 4, 5]) == 2
    assert search(6, [1, 2, 3, 7, 8]) == 3


def test_equal_element_returns_first_position():
    assert search(3, [1, 2, 3, 4, 5]) == 2
    assert search(1, [1, 2, 3]) == 0
    assert search(5, [1, 2, 3, 4, 5]) == 4


def test_duplicates_returns_first_occurrence():
    assert search(3, [1, 3, 3, 3, 5]) == 1
    assert search(2, [2, 2, 2, 2]) == 0
    assert search(4, [1, 2, 3, 4, 4, 4]) == 3


def test_all_elements_greater():
    assert search(0, [1, 2, 3, 4, 5]) == 0


def test_all_elements_smaller():
    assert search(100, [1, 2, 3, 4, 5]) == 5


def test_negative_numbers():
    assert search(-5, [-10, -3, 0, 5]) == 1
    assert search(-3, [-10, -3, 0, 5]) == 1
    assert search(-20, [-10, -3, 0, 5]) == 0
    assert search(10, [-10, -3, 0, 5]) == 4


def test_large_sequence():
    seq = list(range(0, 1000, 2))
    assert search(500, seq) == 250
    assert search(501, seq) == 251
    assert search(-1, seq) == 0
    assert search(2000, seq) == 500


def test_sequence_returned_not_modified():
    seq = [1, 2, 3, 4, 5]
    original = seq.copy()
    search(3, seq)
    assert seq == original


def test_does_not_use_builtin_search():
    # comportamento em sequencia nao ordenada nao deve ser assumido,
    # mas o retorno deve ser o primeiro i com x <= seq[i]
    seq = [5, 1, 4, 2, 3]
    # x=3 <= seq[0]=5 -> retorna 0
    assert search(3, seq) == 0
    # x=6 nao e <= nenhum elemento -> retorna len
    assert search(6, seq) == 5
