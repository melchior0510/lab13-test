#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.gpa(scores=b":")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    var_0 = calc_.gpa(scores=(3.4,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_6 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=None)
    assert var_6 == 0


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"sY\xc3\x9fX\xe238.\xa7}\xc5\x94W~\xf4")


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Y\x15\x8a\xb0\xe7VS\xeb&\xbc=\x98\x03")


def test_4():
    var_0 = calc_.gpa(scores=(3.4,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_9 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=set())
    assert var_9 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_9)


def test_5():
    var_0 = calc_.gpa(scores=b":")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores={-1119.96, False})


def test_6():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=150, credits=set(), has_violation=[-1210])


def test_7():
    var_0 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-3887, credits="]", has_violation=var_0)


def test_8():
    var_21 = 10
    var_29 = calc_.total_score(
        att=var_21, lab=False, quiz1=var_21, quiz2=var_21, exam=var_21
    )
    assert var_29 == 40


def test_9():
    var_0 = lambda *args, **kwargs: "{L|zso+8@"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1773, lab=var_0, quiz1=4, quiz2=70, exam="NT:=^>u9^D\rT0z"
        )


def test_10():
    var_16 = set
    with pytest.raises(ValueError):
        calc_.total_score(
            att=739.95, lab=var_16, quiz1=var_16, quiz2=var_16, exam=294.27
        )


def test_11():
    var_16 = list
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=-1597,
            quiz1=b"\xf1\xed\xdd\xaeF\xdb\xb0B:{\xa4\xed\xaa\xe25",
            quiz2=var_16,
            exam=-708,
        )


def test_12():
    var_0 = calc_.gpa(scores=(3.4,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_6 = calc_.scholarship(
        gpa_val=var_0, credits=216, has_violation="y4^N[9Ree&\x0cqY"
    )
    assert var_6 == 0


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"d\xd5\xc58\xb4\xf4\xd8\xc1+\xb4\xd6\xd7")


def test_14():
    var_0 = -783.2
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=var_0, has_violation=set())


def test_15():
    var_0 = calc_.gpa(scores=(3.4,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_6 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=None)
    assert var_6 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_6,
            lab=var_6,
            quiz1=var_0,
            quiz2=503.1,
            exam=b"\xe4\xdaD!\x80\xfc\xea\xee\xba\xaa",
        )


def test_16():
    var_16 = calc_.letter_grade(score=76.31)
    assert var_16 == "C"


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b">\x0f\xd8Q")


def test_18():
    var_21 = 1
    with pytest.raises(ValueError):
        calc_.total_score(att=2, lab=True, quiz1=var_21, quiz2=-166.85, exam=3865)


def test_19():
    var_21 = 1108
    with pytest.raises(ValueError):
        calc_.total_score(att=2, lab=True, quiz1=var_21, quiz2=-166.85, exam=3865)


def test_20():
    var_0 = calc_.gpa(scores=(3.4,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=518.24,
            quiz1="J7I&#JI-T7fTL{",
            quiz2=lambda *args, **kwargs: False,
            exam=complex,
        )


def test_21():
    var_0 = True
    var_23 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=set())
    assert var_23 == 0
    var_27 = lambda *args, **kwargs: "HZlv7n"
    var_31 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_31 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_31, quiz1=-1776.94, quiz2=var_27, exam=var_27
        )


def test_22():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=1504.1)


def test_23():
    var_0 = False
    var_36 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_36 == 0
    var_38 = calc_.total_score(
        att=False, lab=True, quiz1=var_36, quiz2=True, exam=var_0
    )
    assert var_38 == 2
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_0, quiz1=var_0, quiz2=var_38, exam=-1612)


def test_24():
    var_0 = True
    var_49 = calc_.scholarship(gpa_val=3.0, credits=var_0, has_violation=[])
    assert var_49 == 50


def test_25():
    var_0 = False
    var_63 = calc_.scholarship(gpa_val=4, credits=False, has_violation=var_0)
    assert var_63 == 50


def test_26():
    var_0 = 2742
    var_111 = calc_.scholarship(gpa_val=3.4, credits=var_0, has_violation=None)
    assert var_111 == 70
