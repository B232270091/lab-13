import pytest

import calc


def test_scholarship_returns_zero_below_minimum_gpa():
    assert calc.scholarship(2.99, 15, False) == 0


@pytest.mark.parametrize(
    "components",
    [
        pytest.param((11, 20, 5, 5, 15), id="attendance-above-maximum"),
        pytest.param((5, -1, 5, 5, 15), id="lab-below-minimum"),
        pytest.param((5, 51, 5, 5, 15), id="lab-above-maximum"),
        pytest.param((5, 20, 11, 5, 15), id="quiz1-above-maximum"),
        pytest.param((5, 20, 5, -1, 15), id="quiz2-below-minimum"),
        pytest.param((5, 20, 5, 5, 31), id="exam-above-maximum"),
    ],
)
def test_total_score_rejects_one_out_of_range_component(components):
    with pytest.raises(ValueError):
        calc.total_score(*components)
