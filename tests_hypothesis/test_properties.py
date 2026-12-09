"""Хэсэг B: Hypothesis — шинж чанарт суурилсан тестүүд (спецификацийг oracle болгоно)."""
import pytest
from hypothesis import given, settings, strategies as st

import calc

GRADES = {"A", "B", "C", "D", "F"}
ORDER = "FDCBA"  # өсөх дарааллаар


# 1. ГАРАЛТЫН ОЛОНЛОГ: хүчинтэй оноо бүрт дүн A..F-ийн нэг
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADES


# 2. АЛДААНЫ ГЭРЭЭ: мужаас гадуур оноо ValueError өгнө
@given(score=st.one_of(
    st.floats(max_value=-0.0001, allow_nan=False, allow_infinity=True),
    st.floats(min_value=100.0001, allow_nan=False, allow_infinity=True)))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3. МОНОТОН: оноо өсөхөд дүн буурахгүй
@given(a=st.floats(min_value=0, max_value=100, allow_nan=False),
       b=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_monotonic(a, b):
    lo, hi = sorted((a, b))
    assert ORDER.index(calc.letter_grade(lo)) <= ORDER.index(calc.letter_grade(hi))


# 4. МУЖ/ИНВАРИАНТ: голч 0..4 хооронд
@given(scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False), min_size=1))
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 5. МЕТАМОРФ: голч нь жагсаалтын дарааллаас үл хамаарна
@given(scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False), min_size=1))
def test_gpa_order_independent(scores):
    assert calc.gpa(scores) == pytest.approx(calc.gpa(list(reversed(scores))))


# 6. АЛДААНЫ ГЭРЭЭ: хоосон жагсаалтад ValueError
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# 7. МОНОТОН: зөрчилгүй үед gpa өсөхөд тэтгэлэг буурахгүй
@given(g1=st.floats(min_value=0, max_value=4), g2=st.floats(min_value=0, max_value=4),
       credits=st.integers(min_value=0, max_value=30))
def test_scholarship_monotonic_in_gpa(g1, g2, credits):
    lo, hi = sorted((g1, g2))
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


# 8. ГАРАЛТЫН ОЛОНЛОГ + ЗӨРЧИЛ: зөвхөн {0,50,70,100}; зөрчилтэй бол үргэлж 0
@given(g=st.floats(min_value=0, max_value=4), credits=st.integers(min_value=0, max_value=30),
       v=st.booleans())
def test_scholarship_values_and_violation(g, credits, v):
    r = calc.scholarship(g, credits, v)
    assert r in {0, 50, 70, 100}
    if v:
        assert r == 0


# 9. АЛДААНЫ ГЭРЭЭ: gpa/credits мужаас гадуур бол ValueError
@given(g=st.one_of(st.floats(max_value=-0.001, allow_nan=False),
                   st.floats(min_value=4.001, allow_nan=False)),
       credits=st.integers(min_value=0, max_value=30), v=st.booleans())
def test_scholarship_invalid_raises(g, credits, v):
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, v)


# 10. total_score: ӨРГӨН мужаар (-5..60) үүсгэж, спецификацийг шалгана
# Хүчинтэй (спецификацийн) муж: ирц 0-10, лаб 0-40, сорил 0-10, шалгалт 0-30
_wide = st.integers(min_value=-5, max_value=60)


def _valid(att, lab, q1, q2, ex):
    return (0 <= att <= 10 and 0 <= lab <= 40 and 0 <= q1 <= 10
            and 0 <= q2 <= 10 and 0 <= ex <= 30)


@settings(max_examples=2000)
@given(att=_wide, lab=_wide, q1=_wide, q2=_wide, ex=_wide)
def test_total_score_contract(att, lab, q1, q2, ex):
    if _valid(att, lab, q1, q2, ex):
        t = calc.total_score(att, lab, q1, q2, ex)
        assert t == att + lab + q1 + q2 + ex
        assert 0 <= t <= 100          # спец: ҮРГЭЛЖ 0-100
    else:
        with pytest.raises(ValueError):
            calc.total_score(att, lab, q1, q2, ex)


# 11. ТАЛБАР БҮРИЙН ЗААГ: бусад талбар хүчинтэй үед нэг талбарыг мужаас гаргавал ValueError
# (бүгдийг зэрэг санамсаргүй үүсгэхээс хавьгүй найдвартай — заагийн алдааг тодорхой онилдог)
_LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}


@given(field=st.sampled_from(sorted(_LIMITS)), over=st.integers(min_value=1, max_value=20),
       under=st.booleans())
def test_total_score_single_field_out_of_range(field, over, under):
    args = {k: 0 for k in _LIMITS}
    args[field] = -over if under else _LIMITS[field] + over
    with pytest.raises(ValueError):
        calc.total_score(**args)
