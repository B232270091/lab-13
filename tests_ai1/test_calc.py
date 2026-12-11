import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [(89.99, "B"), (90, "A")],
)
def test_letter_grade_at_a_cutoff(score, expected):
    assert calc.letter_grade(score) == expected


def test_letter_grade_rejects_score_above_100():
    with pytest.raises(ValueError):
        calc.letter_grade(101)


def test_gpa_averages_grade_points():
    assert calc.gpa([100, 80, 70, 60, 0, 95]) == pytest.approx(7 / 3)


def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [(3.8, 15, 100), (3.4, 12, 70), (3.0, 12, 50)],
)
def test_scholarship_at_award_thresholds(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_scholarship_returns_zero_for_violation():
    assert calc.scholarship(3.8, 15, True) == 0


def test_scholarship_rejects_gpa_above_four():
    with pytest.raises(ValueError):
        calc.scholarship(4.01, 15, False)


def test_total_score_at_component_maximums():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.xfail(strict=True, raises=pytest.fail.Exception, reason="calc.py accepts lab=41")
def test_total_score_rejects_lab_above_40():
    with pytest.raises(ValueError):
        calc.total_score(7, 41, 8, 9, 20)
