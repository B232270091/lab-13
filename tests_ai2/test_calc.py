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
