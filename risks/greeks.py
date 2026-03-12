from pricer import price

def delta(option, model, engine, bump=1e-4):

    original_spot = option.spot

    option.spot = original_spot + bump
    price_up = price(option, model, engine)

    option.spot = original_spot - bump
    price_down = price(option, model, engine)

    option.spot = original_spot

    return (price_up - price_down) / (2*bump)