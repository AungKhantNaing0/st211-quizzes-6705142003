import pytest

def test_ordered_list():
    assert ["A", "B", "C"] == list("ABC")

def test_unordered_list_contents():
    assert sorted([9, 2, 6]) == [2, 6, 9]

def test_dictionary_order_does_not_matter():
    actual = {"role": "student", "id": 5}
    assert actual == {"id": 5, "role": "student"}

def test_set_intersection():
    assert {"Python", "Git"} & {"Git", "SQL"} == {"Git"}

def test_disjoint_sets():
    assert {"A", "B"}.isdisjoint({"C", "D"})

def test_float_tolerance():
    assert 0.1 + 0.2 == pytest.approx(0.3)

def test_exact_decimal_comparison_is_unreliable():
    assert 0.1 + 0.2 != 0.3
