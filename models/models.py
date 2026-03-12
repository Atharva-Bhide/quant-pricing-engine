import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt

class MonteCarlo(): # Agnostic to type unless path dependent
    """
    Monte carlo method prices the option using monte carlo simulation
    of final prices are discounting payoff
    """

    mc_paths = 100
    mc_iterations = 100
    
    def __init__(self, option_instrument):
        self.option_instrument = option_instrument # option_instrument is an instance of Option
        
    def price_one_iteration(self):
        
        sample = np.random.normal(0, self.option_instrument.expiry**0.5, self.mc_paths)
        
        terminal_price = []
        for s in sample:
            f1 = (self.option_instrument.rate - (self.option_instrument.volatility**2)/2)*self.option_instrument.expiry
            f2 = self.option_instrument.volatility*s
            
            ST = self.option_instrument.spot_price*np.exp(f1 + f2)
            terminal_price.append(ST)
            
        terminal_payoff = []
        for s in terminal_price:
            pay = self.option_instrument.payoff(s)
            terminal_payoff.append(pay)
            
        discounting = np.exp(-self.option_instrument.rate*self.option_instrument.expiry)
        return discounting*np.mean(terminal_payoff)
    
    def price_distribution(self):
        price_dist = []
        itr = 0
        while itr < self.mc_iterations:
            price_dist.append(self.price_one_iteration())
            itr = itr + 1
            
        return price_dist
    
    def option_price(self):
        return np.mean(self.price_distribution())
    
    @property
    def plot_price_distribution(self):
        plt.hist(self.price_distribution(), bins = int(self.mc_iterations**0.5))
        plt.xlabel(f'option prices: total MC iterations {self.mc_iterations}')
        plt.ylabel('frequency')
        plt.show()
    
class BlackSholes():
    def __init__(self, option_instrument):
        self.option_instrument = option_instrument # option_instrument is an instance of Option
         
    def option_price(self):
        
        f1 = self.option_instrument.volatility* self.option_instrument.expiry
        
        f2 = np.log(self.option_instrument.spot_price/ self.option_instrument.strike_price) 
        f3 = (self.option_instrument.rate + (self.option_instrument.volatility**2)/2)*self.option_instrument.expiry
        
        d1 = (1/f1)*(f2+f3)
        d2 = d1 - f1
        
        if self.option_instrument.option_type == 'call':
            f1 = self.option_instrument.spot_price*norm.cdf(d1) 
            
            f2 = np.exp(-self.option_instrument.rate*self.option_instrument.expiry)
            f2 = self.option_instrument.strike_price*f2*norm.cdf(d2)
            
            return f1 - f2
        
        elif self.option_instrument.option_type == 'put':
            f1 = self.option_instrument.spot_price*norm.cdf(-d1) 
            
            f2 = np.exp(-self.option_instrument.rate*self.option_instrument.expiry)
            f2 = self.option_instrument.strike_price*f2*norm.cdf(-d2)
            
            return f2 - f1
        
    def digital_by_replication(self, replication_bump=1, payment=10):
        self.option_instrument.strike_price = self.option_instrument.strike_price - replication_bump
        low_price = self.option_price()
        
        self.option_instrument.strike_price = self.option_instrument.strike_price + 2*replication_bump
        high_price = self.option_price()
        
        if self.option_instrument.option_type == 'call':
            return payment*(low_price - high_price)/ 2*replication_bump
        elif self.option_instrument.option_type == 'put':
            return payment*(high_price - low_price)/ 2*replication_bump
    
    
        