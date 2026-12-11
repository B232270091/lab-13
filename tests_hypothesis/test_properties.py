from hypothesis import example, given, strategies as st
import pytest

import calc


GRADES = ("F", "D", "C", "B", "A")
SCORES = st.floats(min_value=0, max_value=100, allow_nan=False)
GPA_VALUES = st.floats(min_value=0, max_value=4, allow_nan=False)
CREDITS = st.integers(min_value=0, max_value=100)
FIELD_LIMITS = (("att", 10), ("lab", 40), ("quiz1", 10), ("quiz2", 10), ("exam", 30))
VALID_COMPONENTS = st.tuples(
    *(st.integers(min_value=0, max_value=limit) for _, limit in FIELD_LIMITS)
)


@given(score=SCORES)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADES


@given(left=SCORES, right=SCORES)
def test_letter_grade_is_monotone(left, right):
    low, high = sorted((left, right))
    assert GRADES.index(calc.letter_grade(low)) <= GRADES.index(calc.letter_grade(high))


@given(score=st.one_of(st.integers(-1000, -1), st.integers(101, 1000)))
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(scores=st.lists(SCORES, min_size=1, max_size=20))
def test_gpa_stays_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(SCORES, min_size=1, max_size=20))
def test_gpa_unchanged_by_reversing_order(scores):
    assert calc.gpa(scores) == calc.gpa(scores[::-1])


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(gpa=GPA_VALUES, credits=CREDITS, violation=st.booleans())
def test_scholarship_in_valid_set(gpa, credits, violation):
    assert calc.scholarship(gpa, credits, violation) in {0, 50, 70, 100}


@given(left=GPA_VALUES, right=GPA_VALUES, credits=CREDITS)
def test_scholarship_is_monotone_in_gpa(left, right, credits):
    low, high = sorted((left, right))
    assert calc.scholarship(low, credits, False) <= calc.scholarship(high, credits, False)


@given(gpa=GPA_VALUES, credits=CREDITS)
def test_scholarship_is_zero_with_violation(gpa, credits):
    assert calc.scholarship(gpa, credits, True) == 0


@given(
    gpa=st.one_of(st.integers(-1000, -1), st.integers(5, 1000)),
    credits=CREDITS,
    violation=st.booleans(),
)
def test_scholarship_rejects_out_of_range_gpa(gpa, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, violation)


@given(gpa=GPA_VALUES, credits=st.integers(-1000, -1), violation=st.booleans())
def test_scholarship_rejects_negative_credits(gpa, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, violation)


@given(components=VALID_COMPONENTS)
def test_total_score_stays_in_range(components):
    assert 0 <= calc.total_score(*components) <= 100


@pytest.mark.parametrize(
    ("field", "side"),
    [
        pytest.param(
            index,
            side,
            id=f"{name}-{side}",
            marks=pytest.mark.xfail(
                strict=True,
                raises=pytest.fail.Exception,
                reason="calc.py accepts lab scores from 41 to 50",
            ) if (name, side) == ("lab", "above") else (),
        )
        for index, (name, _) in enumerate(FIELD_LIMITS)
        for side in ("below", "above")
    ],
)
# For lab-above, distance=1 sets lab to 41 while the other fields remain zero.
@example(components=(0, 0, 0, 0, 0), distance=1)
@given(components=VALID_COMPONENTS, distance=st.integers(min_value=1, max_value=1000))
def test_total_score_rejects_one_invalid_field(field, side, components, distance):
    values = list(components)
    limit = FIELD_LIMITS[field][1]
    values[field] = -distance if side == "below" else limit + distance

    with pytest.raises(ValueError):
        calc.total_score(*values)
