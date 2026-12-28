def call_payoff(spot: float, strike: float) -> float:
    if spot < 0:
        raise ValueError("Spot value must not be negative")

    payoff = max(spot - strike, 0)

    return payoff


def put_payoff(spot: float, strike: float) -> float:
    if spot < 0:
        raise ValueError("Spot value must not be negative")
    payoff = max(strike - spot, 0)

    return payoff
