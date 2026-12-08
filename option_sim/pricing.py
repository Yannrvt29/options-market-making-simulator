"""European call pricing, no dividends; contract multiplier 1.

Scalar inputs only. Time is in years; rate and volatility are annual decimals.
Initial domain: finite inputs, spot/strike/maturity/volatility strictly positive.
The continuously compounded rate may be negative.
"""

import numpy as np
from scipy.special import ndtr




def validate_input(spot, strike, maturity, rate, volatility):
    values = [spot, strike, maturity, rate, volatility]
    if ~ np.all(np.isfinite(values)):
        raise ValueError("All imput must be finite")
    if ~ np.all(np.array([spot, strike, maturity, volatility]) > 0):
        raise ValueError("Spot, Strike, Maturity and Volatility must be positive")




def call_price(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
) -> float:
    """Return the Black-Scholes call value for one unit of underlying."""
    validate_input(spot, strike, maturity,rate,volatility)

    d1 = (np.log(spot/strike) + (rate + 0.5*volatility**2)*maturity)/(volatility*np.sqrt(maturity))
    d2 = d1 - volatility*np.sqrt(maturity)
    call_price = spot*ndtr(d1) - strike*np.exp(-rate*maturity)*ndtr(d2)
    return call_price
    #  calculate d1, d2, then the discounted call value.
    



def put_price(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
) -> float: 
    validate_input(spot, strike, maturity,rate,volatility)
    d1 = (np.log(spot/strike) + (rate + 0.5*volatility**2)*maturity)/(volatility*np.sqrt(maturity))
    d2 = d1 - volatility*np.sqrt(maturity)

    put_price = strike*np.exp(-rate*maturity)*ndtr(-d2) - spot*ndtr(-d1)
    return put_price


def put_delta(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
) -> float:
    """Return d(put value)/d(spot), holding all other inputs fixed."""
    validate_input(spot, strike, maturity,rate,volatility)
    delta = -ndtr(-(np.log(spot / strike) + (rate + 0.5 * volatility**2) * maturity) / (volatility * np.sqrt(maturity)))
    return delta


def call_delta(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
) -> float:
    """Return d(call value)/d(spot), holding all other inputs fixed."""
    validate_input(spot, strike, maturity,rate,volatility)
    delta = ndtr((np.log(spot/strike) + (rate + 0.5*volatility**2)*maturity)/(volatility*np.sqrt(maturity)))
    return delta

def call_payoff(spot, strike):
    payoff = max(0, spot-strike)
    return payoff

def put_payoff(spot,strike):
    payoff = max(0,strike-spot)
    return payoff

    
