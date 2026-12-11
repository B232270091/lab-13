# Qwen — тест үүсгэх хүсэлтүүд

- **Туслах** Qwen
- **Загвар, хувилбар** Qwen2.5-Coder-3B-Instruct Q4_K_M, llama.cpp b13171, CPU, seed 13, temperature 0
- **Огноо** 2026-12-11 (Улаанбаатар)

## Эхний хүсэлт

````text
Write the first pass of a pytest suite for the Python module below. Use its module docstring as the test oracle, even if the implementation behaves differently. Cover normal calls to all four public functions and include boundary and invalid-input cases. When testing invalid total_score input, make just one component invalid and keep the rest valid. Use pytest parametrization where useful. Limit the first pass to at most 12 collected cases with one behavior per case.

Use only pytest and import calc. Do not edit the module, mark tests xfail, run tools, or include explanation. Return one Python code block for test_calc.py.

Unchanged calc.py:
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
````

## Хамралтын хэмжилтийн дараах хүсэлт

````text
Write a second pass for this pytest experiment. Add tests in a separate module called test_missing.py. Our pytest-cov term-missing report for the first suite shows that calc.py lacks lines 47, 61, 63, 65, 67. Its coverage JSON also lists missing branch edges 46 -> 47, 60 -> 61, 62 -> 63, 64 -> 65, 66 -> 67. Target those missing paths without duplicating cases from the first suite. Use the module docstring as the oracle. Keep at most 10 additional collected cases and use parametrization where useful. Use only pytest and import calc. Do not edit existing tests or mark new tests xfail. Do not run tools. Return just one concise Python code block for the new test_missing.py. List each parameter row once and end the code block after the last test.

Unchanged calc.py:
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam

Existing test_calc.py:
import pytest
from calc import letter_grade, gpa, scholarship, total_score

# Test cases for letter_grade function
@pytest.mark.parametrize("score, expected", [
    (95, "A"),
    (85, "B"),
    (75, "C"),
    (65, "D"),
    (55, "F"),
    (100, "A"),
    (0, "F"),
    (-1, ValueError),
    (101, ValueError),
])
def test_letter_grade(score, expected):
    if expected is ValueError:
        with pytest.raises(expected):
            letter_grade(score)
    else:
        assert letter_grade(score) == expected

# Test cases for gpa function
@pytest.mark.parametrize("scores, expected", [
    ([90, 80, 70], 3.0),
    ([100, 95, 90], 4.0),
    ([0, 0, 0], 0),
    ([], ValueError),
])
def test_gpa(scores, expected):
    if expected is ValueError:
        with pytest.raises(expected):
            gpa(scores)
    else:
        assert gpa(scores) == expected

# Test cases for scholarship function
@pytest.mark.parametrize("gpa_val, credits, has_violation, expected", [
    (3.8, 15, False, 100),
    (3.4, 12, False, 70),
    (3.0, 10, False, 50),
    (3.8, 15, True, 0),
    (3.4, 12, True, 0),
    (3.0, 10, True, 0),
    (0, 0, False, 0),
    (4, 0, False, 50),
    (0, 0, True, 0),
    (4, 0, True, 0),
])
def test_scholarship(gpa_val, credits, has_violation, expected):
    if expected is ValueError:
        with pytest.raises(expected):
            scholarship(gpa_val, credits, has_violation)
    else:
        assert scholarship(gpa_val, credits, has_violation) == expected

# Test cases for total_score function
@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam, expected", [
    (10, 40, 10, 10, 30, 100),
    (0, 0, 0, 0, 0, 0),
])
def test_total_score(att, lab, quiz1, quiz2, exam, expected):
    if expected is ValueError:
        with pytest.raises(expected):
            total_score(att, lab, quiz1, quiz2, exam)
    else:
        assert total_score(att, lab, quiz1, quiz2, exam) == expected
````

## Давхардсан хариуны дараах нарийвчилсан хүсэлт

````text
Create only new pytest tests for this coverage gap. The previous response repeated the first suite, which is already on disk. Do not repeat normal cases. Missing lines: 47, 61, 63, 65, 67. Missing branch edges: 46 -> 47, 60 -> 61, 62 -> 63, 64 -> 65, 66 -> 67.

Return one small Python code block with two test functions: one invalid scholarship case and one parametric total_score rejection test. The latter must have exactly four cases, with only attendance, lab, one quiz, or exam invalid in each case. Use the adjacent integer outside the boundary specified in the module docstring, keep the other components at zero, and use pytest.raises(ValueError). Follow the specification even if the current code behaves differently. Do not mark anything xfail and do not change calc.py.

Unchanged calc.py:
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
````
