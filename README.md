# Equity options risk tool

A small Python tool for pricing equity options and measuring the risk of a portfolio. I'm building it step by step to understand how options work, with tests for each part.

## Working now

- Payoff at expiry for calls and puts

## Next

- Black-Scholes prices for European calls and puts
- Put-call parity checks
- Greeks: delta, gamma, vega and theta
- Implied volatility from market prices
- Portfolio value and stress tests for share price and volatility moves

## Running the tests

Requires [uv](https://docs.astral.sh/uv/).

```
uv sync
uv run pytest
```

## Limits

The pricing will cover European options only, with constant volatility and no dividends.
