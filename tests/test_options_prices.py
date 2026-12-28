import pytest
from options_pricing.options_prices import call_price, put_price
from collections.abc import Callable


@pytest.mark.parametrize(
    "pricing_function, stock_price, strike_price, interest_rate, time_to_expiry, volatility, expected",
    [
        (call_price, 100, 100, 0.05, 1, 0.2, 10.45),
        (call_price, 100, 100, 0.05, 2, 0.2, 16.13),
        (call_price, 110, 100, 0.05, 1, 0.2, 17.66),
        (call_price, 100, 100, 0.05, 1, 0.3, 14.23),
        (put_price, 100, 100, 0.05, 1, 0.2, 5.57),
        (put_price, 100, 100, 0.05, 2, 0.2, 6.61),
        (put_price, 110, 100, 0.05, 1, 0.2, 2.79),
        (put_price, 100, 100, 0.05, 1, 0.3, 9.35),
    ],
)
def test_known_prices(
    pricing_function: Callable[..., float],
    stock_price: float,
    strike_price: float,
    interest_rate: float,
    time_to_expiry: float,
    volatility: float,
    expected: float,
) -> None:
    price = pricing_function(
        stock_price, strike_price, interest_rate, time_to_expiry, volatility
    )

    assert price == pytest.approx(expected, abs=0.01)
