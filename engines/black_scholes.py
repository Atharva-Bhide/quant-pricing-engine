import numpy as np
from scipy.stats import norm


def bsm(option, model):
    
    S = option.spot
    K = option.strike
    T = option.maturity
    r = model.r
    sigma = model.sigma

    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)

    if option.option_type == "call":
        price = S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)
    else:
        price = K*np.exp(-r*T)*norm.cdf(-d2) - S*norm.cdf(-d1)

    return price
