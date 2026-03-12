from instruments.european_option import EuropeanOption
from models.gbm import GBMModel
from pricer import price
from risks.greeks import delta

option = EuropeanOption(
    strike_price=100,
    expiry=1,
    option_type="call"
)

model = GBMModel(
    r=0.05,
    sigma=0.2
)

p = price(option, model, engine="bsm")

d = delta(option, model)

print("Price:", p)
print("Delta:", d)