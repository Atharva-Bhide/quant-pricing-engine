from engines.black_scholes import bsm as bs_price

def price(option, model, engine="bsm"):

    if engine == "bsm":
        return bs_price(option, model)

    else:
        raise ValueError("Unknown engine")

