import matplotlib.pyplot as plt
from base_instruments import Option
from greeks import Greeks

class PlotGreeks(Greeks):
    def __init__(self, spot_price, strike_price, expiry, volatility, rate, option_type, Pricer, bump = 1, method = 'two sided'):
        super().__init__(spot_price, strike_price, expiry, volatility, rate, option_type, Pricer, bump, method)
        
    def plot_delta_with_spot(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.spot_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Delta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Spot')
        plt.ylabel('Delta')
        plt.show() 
        
    def plot_theta_with_spot(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.spot_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Theta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Spot')
        plt.ylabel('Theta')
        plt.show() 
        
    def plot_gamma_with_spot(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.spot_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Gamma)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Spot')
        plt.ylabel('Gamma')
        plt.show() 
        
    def plot_rho_with_spot(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.spot_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Rho)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Spot')
        plt.ylabel('Rho')
        plt.show() 
        
    def plot_vega_with_spot(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.spot_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Vega)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Spot')
        plt.ylabel('Vega')
        plt.show() 
        
    def plot_delta_with_strike(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.strike_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Delta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Strike')
        plt.ylabel('Delta')
        plt.show() 
        
    def plot_gamma_with_strike(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.strike_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Gamma)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Strike')
        plt.ylabel('Gamma')
        plt.show() 
        
    def plot_rho_with_strike(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.strike_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Rho)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Strike')
        plt.ylabel('Rho')
        plt.show() 
        
    def plot_theta_with_strike(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.strike_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Theta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Strike')
        plt.ylabel('Theta')
        plt.show() 
        
    def plot_vega_with_strike(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.strike_price = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Vega)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Strike')
        plt.ylabel('Vega')
        plt.show() 
        
    def plot_delta_with_rate(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.rate = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Delta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Rate')
        plt.ylabel('Delta')
        plt.show() 
        
    def plot_gamma_with_rate(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.rate = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Gamma)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Rate')
        plt.ylabel('Gamma')
        plt.show() 
        
    def plot_rho_with_rate(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.rate = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Rho)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Rate')
        plt.ylabel('Rho')
        plt.show() 
        
    def plot_vega_with_rate(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.rate = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Vega)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Rate')
        plt.ylabel('Vega')
        plt.show() 
        
    def plot_theta_with_rate(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.rate = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Theta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Rate')
        plt.ylabel('Theta')
        plt.show() 
        
    def plot_delta_with_vol(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.volatility = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Delta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Vol')
        plt.ylabel('Delta')
        plt.show() 
        
    def plot_gamma_with_vol(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.volatility = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Gamma)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Vol')
        plt.ylabel('Gamma')
        plt.show() 
        
    def plot_rho_with_vol(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.volatility = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Rho)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Vol')
        plt.ylabel('Rho')
        plt.show() 
        
    def plot_vega_with_vol(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.volatility = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Vega)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Vol')
        plt.ylabel('Vega')
        plt.show() 
        
    def plot_theta_with_vol(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.volatility = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Theta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Vol')
        plt.ylabel('Theta')
        plt.show() 

    def plot_delta_with_expiry(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.expiry = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Delta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Expiry')
        plt.ylabel('Delta')
        plt.show() 
        
    def plot_gamma_with_expiry(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.expiry = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Gamma)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Expiry')
        plt.ylabel('Gamma')
        plt.show() 
        
    def plot_rho_with_expiry(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.expiry = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Rho)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Expiry')
        plt.ylabel('Rho')
        plt.show() 
        
    def plot_vega_with_expiry(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.expiry = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Vega)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Expiry')
        plt.ylabel('Vega')
        plt.show() 

    def plot_theta_with_expiry(self, variable_range):

        option_prices = []
        for x in variable_range:
            self.expiry = x
            self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
            greeks = Greeks(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate, self.option_type, self.Pricer, self.bump, self.method)
            
            option_prices.append(greeks.Theta)
    
        plt.plot(variable_range, option_prices)
        plt.xlabel('Expiry')
        plt.ylabel('Theta')
        plt.show() 