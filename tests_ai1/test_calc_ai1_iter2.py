"""Хэсэг C — AI 1 (Claude), 2-р давталт.
mutmut-ийн эхний гүйлтээр 25 mutant амьд үлдсэн: бүгд `raise ValueError("...")` доторх
алдааны МЕССЕЖИЙГ өөрчилсөн mutant (None, "XX..XX", жижиг/том үсэг). Анхны тестүүд
зөвхөн ValueError гарахыг шалгаж, мессежийг шалгаагүй. Энд мессежийг яг таг шалгана.
"""
import pytest
import calc


def _msg(func, *args):
    with pytest.raises(ValueError) as exc:
        func(*args)
    return str(exc.value)


@pytest.mark.parametrize("score", [-1, 101, -0.5, 250])
def test_letter_grade_error_message(score):
    assert _msg(calc.letter_grade, score) == f"Оноо 0-100 хооронд байх ёстой: {score}"


def test_gpa_empty_error_message():
    assert _msg(calc.gpa, []) == "Дүнгүй голч бодох боломжгүй"


@pytest.mark.parametrize("gpa_val,credits", [(-0.1, 12), (4.1, 12), (3.5, -1)])
def test_scholarship_error_message(gpa_val, credits):
    assert _msg(calc.scholarship, gpa_val, credits, False) == "Буруу оролт"


@pytest.mark.parametrize("args,expected", [
    ((-1, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
    ((11, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
    ((0, -1, 0, 0, 0), "Лаб 0-40 хооронд"),
    ((0, 51, 0, 0, 0), "Лаб 0-40 хооронд"),
    ((0, 0, -1, 0, 0), "Сорил 0-10 хооронд"),
    ((0, 0, 11, 0, 0), "Сорил 0-10 хооронд"),
    ((0, 0, 0, -1, 0), "Сорил 0-10 хооронд"),
    ((0, 0, 0, 11, 0), "Сорил 0-10 хооронд"),
    ((0, 0, 0, 0, -1), "Шалгалт 0-30 хооронд"),
    ((0, 0, 0, 0, 31), "Шалгалт 0-30 хооронд"),
])
def test_total_score_error_message(args, expected):
    assert _msg(calc.total_score, *args) == expected
