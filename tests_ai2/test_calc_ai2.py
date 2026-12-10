import pytest
from calc import letter_grade, gpa, scholarship, total_score


# ===== LETTER GRADE TESTS =====

@pytest.mark.parametrize("score, expected", [
    (0, "F"),
    (59.99, "F"),
    (60, "D"),
    (69.99, "D"),
    (70, "C"),
    (79.99, "C"),
    (80, "B"),
    (89.99, "B"),
    (90, "A"),
    (100, "A"),
])
def test_letter_grade(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ===== GPA TESTS =====

def test_gpa_average():
    assert gpa([90, 80, 70, 60, 50]) == 2.0


def test_gpa_all_a():
    assert gpa([90, 95, 100]) == 4.0


def test_gpa_all_f():
    assert gpa([0, 30, 59]) == 0.0


def test_gpa_empty():
    with pytest.raises(ValueError):
        gpa([])


# ===== SCHOLARSHIP TESTS =====

@pytest.mark.parametrize("gpa_val, credits, violation, expected", [
    (3.8, 15, False, 100),
    (4.0, 20, False, 100),
    (3.4, 12, False, 70),
    (3.6, 14, False, 70),
    (3.0, 10, False, 50),
    (3.2, 15, False, 50),
    (2.9, 15, False, 0),
    (4.0, 20, True, 0),
])
def test_scholarship(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("gpa_val, credits", [
    (-1, 10),
    (5, 10),
    (3.5, -1),
])
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# ===== TOTAL SCORE TESTS =====

def test_total_score_normal():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_boundary():
    assert total_score(10, 40, 0, 0, 0) == 50


@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam", [
    (-1, 20, 5, 5, 15),
    (11, 20, 5, 5, 15),
    (5, -1, 5, 5, 15),
    (5, 41, 5, 5, 15),
    (5, 20, -1, 5, 15),
    (5, 20, 11, 5, 15),
    (5, 20, 5, -1, 15),
    (5, 20, 5, 11, 15),
    (5, 20, 5, 5, -1),
    (5, 20, 5, 5, 31),
])
def test_total_score_invalid(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)
