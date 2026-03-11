import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt

# from instruments.base import FinancialInstrument
from base_instruments import Option, DigitalOption
from models import BlackSholes, MonteCarlo
from greeks import Greeks
from greek_plotting import PlotGreeks

MonteCarlo.mc_iterations = 100
MonteCarlo.mc_paths = 10000

option = Option(100, 100, 2, 0.2, 0.15, 'put')
# doption = DigitalOption(100, 110, 1, 0.2, 0.15, 'put', 10)
# print(doption.payoff(120))

# mc_vanilla = MonteCarlo(option)
# mc_digital = MonteCarlo(doption)

# # monte carlo pricer
# print(f"Monte Carlo Price vanilla option is {mc_vanilla.option_price()}")
# mc_vanilla.plot_price_distribution

# print(f"Monte Carlo Price digital option is {mc_digital.option_price()}")
# mc_digital.plot_price_distribution

# # black scholes pricer
# bs_pricer = BlackSholes(option)
# print(f"Black Scholes Price for vanilla is {bs_pricer.option_price()}")
# print(f"Black Scholes Price for digital is {bs_pricer.digital_by_replication(10, 1)}")

# Option greek
# greek = Greeks(100, 100, 11, 0.2, 0.15, 'call', BlackSholes, 1, 'two sided')
# print(greek.Delta)
list_of_params = [0.001, 0.01, 0.1] + [1*x for x in range(1, 20)]
# list_of_params = [0.1, 1, 2, 3, 10, 100]
ploting = PlotGreeks(100, 100, 0.1, 0.25, 0.15, 'call', BlackSholes, 0.05, 'two sided')
ploting.plot_vega_with_spot(list_of_params)

