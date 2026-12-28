import math
import statistics


def calculate_discounted_strike_price(
    strike_price: float, interest_rate: float, time_to_expiry: float
) -> float:

    discounted_strike_price = strike_price * math.exp(-interest_rate * time_to_expiry)

    return discounted_strike_price


def calculate_d1_d2(
    stock_price: float,
    strike_price: float,
    interest_rate: float,
    volatility: float,
    time_to_expiry: float,
) -> tuple[float, float]:

    if min(stock_price, strike_price, interest_rate, volatility, time_to_expiry) <= 0:
        raise ValueError(
            "the input parameters to this function must be greater than zero"
        )

    d1 = (
        math.log(stock_price / strike_price)
        + (interest_rate + volatility**2 / 2) * time_to_expiry
    ) / (volatility * math.sqrt(time_to_expiry))

    d2 = d1 - volatility * math.sqrt(time_to_expiry)

    return d1, d2


def call_price(
    stock_price: float,
    strike_price: float,
    interest_rate: float,
    time_to_expiry: float,
    volatility: float,
) -> float:

    discounted_strike_price = calculate_discounted_strike_price(
        strike_price, interest_rate, time_to_expiry
    )

    d1, d2 = calculate_d1_d2(
        stock_price, strike_price, interest_rate, volatility, time_to_expiry
    )

    delta = statistics.NormalDist().cdf(d1)
    probability_of_exercise = statistics.NormalDist().cdf(d2)

    present_value_of_call_option = (
        stock_price * delta - discounted_strike_price * probability_of_exercise
    )

    return present_value_of_call_option


def put_price(
    stock_price: float,
    strike_price: float,
    interest_rate: float,
    time_to_expiry: float,
    volatility: float,
) -> float:

    discounted_strike_price = calculate_discounted_strike_price(
        strike_price, interest_rate, time_to_expiry
    )

    d1, d2 = calculate_d1_d2(
        stock_price, strike_price, interest_rate, volatility, time_to_expiry
    )

    delta = statistics.NormalDist().cdf(-d1)
    probability_of_exercise = statistics.NormalDist().cdf(-d2)

    present_value_of_option = (
        probability_of_exercise * discounted_strike_price - stock_price * delta
    )

    return present_value_of_option


if __name__ == "__main__":
    call_option_price = call_price(100, 100, 0.05, 1, 0.2)
    put_option_price = put_price(100, 100, 0.05, 1, 0.2)
    print(call_option_price)
    print(put_option_price)
