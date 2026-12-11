#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"M\x17V\x9a$\xa8\x85T/")


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"-\xb5\x80")


def test_2():
    var_14 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation="Буруу оролт:Дүнгүй голч бодох боломжгүй",
    )
    assert var_14 == 0


def test_3():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1, credits="#|o", has_violation=("l3J,_}bbQ", 579, "\x0c")
        )


def test_4():
    var_14 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_14 == 0
    var_46 = calc_.total_score(
        att=var_14, lab=var_14, quiz1=var_14, quiz2=True, exam=var_14
    )
    assert var_46 == 1
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=975, credits=565.29, has_violation=calc_.scholarship)


def test_5():
    var_5 = bool
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1073,
            lab={},
            quiz1=True,
            quiz2=var_5,
            exam=["\n@z\nYERLm\r0:K", False, 584.06],
        )


def test_6():
    var_14 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_14 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_14)


def test_7():
    var_14 = calc_.scholarship(gpa_val=False, credits=False, has_violation={1367.45})
    assert var_14 == 0
    var_18 = [-1727.25]
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_18)


def test_8():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=86, lab=None, quiz1=-672.59, quiz2=complex(1106.54, -898.6), exam=None
        )


def test_9():
    var_14 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_14 == 0
    var_46 = calc_.total_score(
        att=var_14, lab=var_14, quiz1=var_14, quiz2=True, exam=var_14
    )
    assert var_46 == 1


def test_10():
    var_20 = calc_.gpa(scores=(True,))
    assert var_20 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_11():
    var_14 = calc_.scholarship(gpa_val=False, credits=False, has_violation={1367.45})
    assert var_14 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_14, lab=var_14, quiz1=3929.4, quiz2="kO==P6\\K}Iw[", exam=var_14
        )


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"@M\xd0\x80\x97\xd5\xbf\x7f\x8f")


def test_13():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-1, has_violation=("dX&9",))


def test_14():
    var_14 = calc_.scholarship(gpa_val=False, credits=False, has_violation={1367.45})
    assert var_14 == 0
    var_29 = calc_.gpa(scores=(True,))
    assert var_29 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_14, lab=var_14, quiz1=-248, quiz2=set(), exam=int)


def test_15():
    var_14 = 309
    var_29 = calc_.gpa(scores=(True,))
    assert var_29 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=var_29,
            quiz1=var_29,
            quiz2=var_14,
            exam=[-625, False, 2232.39],
        )


def test_16():
    var_14 = calc_.scholarship(gpa_val=False, credits=False, has_violation={1367.45})
    assert var_14 == 0
    var_29 = calc_.gpa(scores=(True,))
    assert var_29 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.8,
            lab=-2089.25,
            quiz1=b'*"',
            quiz2=bytes,
            exam="Лаб 0-40 хооронд.C.Дүнгүй голч бодох боломжгүй.Оноо 0-100 хооронд байх ёстой: ",
        )


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x05[\xf6\xb2f\xcf\x16\xb7\xce@2")


def test_18():
    var_14 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_14 == 0


def test_19():
    var_14 = calc_.scholarship(gpa_val=False, credits=False, has_violation={1367.45})
    assert var_14 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_14,
            lab=1352,
            quiz1={
                "Шалгалт 0-30 хооронд": 1755.95,
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': 4,
            },
            quiz2=("VfA*Ige6%|>M?a", 2321.87, "BB"),
            exam=None,
        )


def test_20():
    var_14 = calc_.scholarship(gpa_val=False, credits=False, has_violation={1367.45})
    assert var_14 == 0
    var_33 = calc_.gpa(scores=(True,))
    assert var_33 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_14, lab=False, quiz1=var_14, quiz2=-1009, exam=abs)


def test_21():
    var_14 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_14 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_14, lab=var_14, quiz1=var_14, quiz2=var_14, exam=4067)


def test_22():
    var_14 = calc_.scholarship(gpa_val=3.8, credits=3, has_violation=None)
    assert var_14 == 50


def test_23():
    var_14 = calc_.scholarship(gpa_val=3.4, credits=208, has_violation=False)
    assert var_14 == 70
    var_61 = calc_.letter_grade(score=var_14)
    assert var_61 == "C"


def test_24():
    var_14 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_14 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_14, lab=var_14, quiz1=var_14, quiz2=var_14, exam=-1218
        )


def test_25():
    var_14 = calc_.scholarship(gpa_val=3.8, credits=1019.55, has_violation=set())
    assert var_14 == 100
