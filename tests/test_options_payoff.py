import pytest
from options_payoff.options_payoff import call_payoff, put_payoff


@pytest.mark.parametrize(
        "spot, strike, expected",
        [
            (120, 90, 30),
            (65, 50, 15),
            (72, 80, 0),
            (120, 120, 0),
            (120.25, 100, 20.25)
        ]
)
def test_call_payoff(spot: float, strike: float , expected: float) -> None:
    assert call_payoff(spot, strike) == pytest.approx(expected)


@pytest.mark.parametrize(
        "spot, strike, expected",
        [
            (65, 50, 0),
            (72, 80, 8),
            (0, 30, 30),
            (88.75, 100, 11.25)
        ]
)
def test_put_payoff(spot: float, strike: float, expected: float) -> None:
    assert put_payoff(spot, strike) == pytest.approx(expected)


@pytest.mark.parametrize("spot", range(0, 200))
@pytest.mark.parametrize("strike", [100])
def test_call_payoff_never_below_zero(spot: float, strike: float) -> None:
    assert call_payoff(spot, strike) >= 0


@pytest.mark.parametrize("spot", range(0, 200))
@pytest.mark.parametrize("strike", [100])
def test_put_payoff_never_below_zero(spot: float, strike: float) -> None:
    assert put_payoff(spot, strike) >= 0

@pytest.mark.parametrize(
        "spot, strike",
        [
            (230, 100)
        ]
)
def test_both_options_never_pay(spot: float, strike: float) -> None:
    assert not (call_payoff(spot, strike) > 0 and put_payoff(spot, strike) > 0)


def test_call_spot_rejects_negative_number() -> None:
    with pytest.raises(ValueError):
        assert call_payoff(-100, 90)

def test_put_spot_rejects_negative_number() -> None:
    with pytest.raises(ValueError):
        assert put_payoff(-124, 234)
