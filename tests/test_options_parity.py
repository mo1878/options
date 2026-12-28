import math

import pytest
from options_pricing.options_prices import call_price, put_price


@pytest.mark.parametrize("stock_price", [90, 100, 110, 120, 130])
@pytest.mark.parametrize("strike_price", [100, 90, 120, 130, 110])
@pytest.mark.parametrize("interest_rate", [0.05, 0.03, 0.02, 0.04])
@pytest.mark.parametrize("volatility", [0.3, 0.2, 0.1, 0.5])
@pytest.mark.parametrize("time_to_expiry", [1, 2, 3, 0.3])
def test_call_put_parity(
    stock_price: float,
    strike_price: float,
    interest_rate: float,
    volatility: float,
    time_to_expiry: float,
) -> None:
    assert (
        call_price(stock_price, strike_price, interest_rate, time_to_expiry, volatility)
        - put_price(
            stock_price, strike_price, interest_rate, time_to_expiry, volatility
        )
    ) == pytest.approx(
        stock_price - (strike_price * math.exp(-interest_rate * time_to_expiry)),
        abs=1e-9,
    )
