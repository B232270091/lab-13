import pytest

from calc import scholarship, total_score


def test_invalid_scholarship():
    with pytest.raises(ValueError):
        scholarship(4.1, 16, True)


@pytest.mark.parametrize(
    "components",
    [
        pytest.param((11, 0, 0, 0, 0), id="attendance"),
        pytest.param(
            (0, 41, 0, 0, 0),
            id="lab",
            marks=pytest.mark.xfail(
                strict=True,
                raises=pytest.fail.Exception,
                reason="calc.py accepts lab=41",
            ),
        ),
        pytest.param((0, 0, 11, 0, 0), id="quiz1"),
        pytest.param((0, 0, 0, 0, 31), id="exam"),
    ],
)
def test_parametric_total_score_rejection(components):
    with pytest.raises(ValueError):
        total_score(*components)
