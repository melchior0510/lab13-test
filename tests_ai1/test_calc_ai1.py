"""Хэсэг C: AI 1 (Claude) — спецификацитай нь өгөөд бичүүлсэн анхны хувилбар."""
import pytest
import calc


@pytest.mark.parametrize("score,expected", [
    (100, "A"), (90, "A"), (89.99, "B"), (80, "B"), (79.99, "C"),
    (70, "C"), (69.99, "D"), (60, "D"), (59.99, "F"), (0, "F"),
])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_basic():
    assert calc.gpa([95, 85, 75, 65, 55]) == 2.0


def test_gpa_single_and_all_a():
    assert calc.gpa([100]) == 4.0
    assert calc.gpa([90, 91, 92]) == 4.0


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score_raises():
    with pytest.raises(ValueError):
        calc.gpa([90, 101])


@pytest.mark.parametrize("gpa_val,credits,violation,expected", [
    (3.8, 15, False, 100), (4.0, 20, False, 100),
    (3.79, 15, False, 70), (3.8, 14, False, 70),
    (3.4, 12, False, 70), (3.39, 12, False, 50), (3.4, 11, False, 50),
    (3.0, 0, False, 50), (2.99, 30, False, 0), (0, 0, False, 0),
    (4.0, 20, True, 0), (3.0, 12, True, 0),
])
def test_scholarship_tiers(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("gpa_val,credits", [(-0.1, 12), (4.1, 12), (3.5, -1)])
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_total_score_valid_sum():
    assert calc.total_score(10, 40, 10, 10, 30) == 100
    assert calc.total_score(0, 0, 0, 0, 0) == 0
    assert calc.total_score(8, 30, 7, 9, 20) == 74


@pytest.mark.parametrize("args", [
    (-1, 0, 0, 0, 0), (11, 0, 0, 0, 0),
    (0, -1, 0, 0, 0), (0, 41, 0, 0, 0),
    (0, 0, -1, 0, 0), (0, 0, 11, 0, 0),
    (0, 0, 0, -1, 0), (0, 0, 0, 11, 0),
    (0, 0, 0, 0, -1), (0, 0, 0, 0, 31),
])
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)
