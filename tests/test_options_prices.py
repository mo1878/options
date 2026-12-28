from collections.abc import Callable

import pytest
from options_pricing.options_payoff import call_payoff
from options_pricing.options_prices import calculate_d1_d2, call_price, put_price


@pytest.mark.parametrize(
    "pricing_function, stock_price, strike_price, interest_rate, "
    "time_to_expiry, volatility, expected",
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


def test_pricing_function_inputs_are_positive() -> None:
    with pytest.raises(ValueError, match="greater than zero"):
        calculate_d1_d2(100, 100, 0.05, -0.2, 1)


def test_pricing_function_results_are_constant() -> None:
    d1, d2 = calculate_d1_d2(100, 100, 0.05, 0.2, 1)

    assert d1 == pytest.approx(0.35, abs=0.01) and d2 == pytest.approx(0.15, abs=0.01)


def test_direction_of_call_pricing_function() -> None:
    call_option_1 = call_price(100, 100, 0.05, 1, 0.2)
    call_option_2 = call_price(100, 100, 0.05, 1, 0.3)

    assert call_option_2 > call_option_1


def test_direction_of_put_pricing_function() -> None:
    put_option_1 = put_price(100, 100, 0.05, 1, 0.2)
    put_option_2 = put_price(100, 100, 0.05, 1, 0.3)

    assert put_option_1 < put_option_2


def test_price_almost_at_expiry() -> None:
    assert call_payoff(110, 100) == pytest.approx(
        call_price(110, 100, 0.05, 0.0001, 0.2), abs=0.01
    )
