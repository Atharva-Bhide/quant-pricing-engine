import matplotlib.pyplot as plt
from base_instruments import Option

class Greeks(Option): # bump and reprice greeks

    def __init__(self, spot_price, strike_price, expiry, volatility, rate, option_type, Pricer, bump = 1, method = 'one sided'): 
        super().__init__(spot_price, strike_price, expiry, volatility, rate, option_type)
        self.Pricer = Pricer
        self.bump = bump
        self.method = method
        self.option_instance = Option(self.spot_price, self.strike_price, self.expiry, self.volatility, self.rate)
        
    @property
    def Delta(self):
        base_pricer = self.Pricer(self.option_instance)
        base_price = base_pricer.option_price()
        
        # bump the spot price
        if self.method == 'one sided':  
            self.option_instance.spot_price = self.option_instance.spot_price + self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            bumped_price = bumped_pricer.option_price()
                   
            return (bumped_price - base_price)/ self.bump
        
        elif self.method == 'two sided':
            # bump up
            self.option_instance.spot_price = self.option_instance.spot_price + self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            up_price = bumped_pricer.option_price()
                   
            # bump down
            self.option_instance.spot_price = self.option_instance.spot_price - 2*self.bump 
            # because bumped up already, to compensate
            
            bumped_pricer = self.Pricer(self.option_instance)
            down_price = bumped_pricer.option_price()
            
            return (up_price - down_price)/ (2*self.bump)
        
    @property
    def Gamma(self): # always two sided
        base_pricer = self.Pricer(self.option_instance)
        base_price = base_pricer.option_price()

        # bump up
        self.option_instance.spot_price = self.option_instance.spot_price + self.bump
        
        bumped_pricer = self.Pricer(self.option_instance)
        up_price = bumped_pricer.option_price()
               
        # bump down
        self.option_instance.spot_price = self.option_instance.spot_price - 2*self.bump
        
        bumped_pricer = self.Pricer(self.option_instance)
        down_price = bumped_pricer.option_price()
        
        return (up_price - 2*base_price + down_price)/ self.bump**2
    
    @property
    def Rho(self):
        base_pricer = self.Pricer(self.option_instance)
        base_price = base_pricer.option_price()
        
        # bump the spot price
        if self.method == 'one sided':  
            self.option_instance.rate = self.option_instance.rate + self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            bumped_price = bumped_pricer.option_price()
                   
            return (bumped_price - base_price)/ self.bump
        
        elif self.method == 'two sided':
            # bump up
            self.option_instance.rate = self.option_instance.rate + self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            up_price = bumped_pricer.option_price()
                   
            # bump down
            self.option_instance.rate = self.option_instance.rate - 2*self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            down_price = bumped_pricer.option_price()
            
            return (up_price - down_price)/ 2*self.bump
        
    @property
    def Vega(self):
        base_pricer = self.Pricer(self.option_instance)
        base_price = base_pricer.option_price()
        
        # bump the spot price
        if self.method == 'one sided':  
            self.option_instance.volatility = self.option_instance.volatility + self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            bumped_price = bumped_pricer.option_price()
                   
            return (bumped_price - base_price)/ self.bump
        
        elif self.method == 'two sided':
            # bump up
            self.option_instance.volatility = self.option_instance.volatility + self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            up_price = bumped_pricer.option_price()
                   
            # bump down
            self.option_instance.volatility = self.option_instance.volatility - 2*self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            down_price = bumped_pricer.option_price()
            
            return (up_price - down_price)/ 2*self.bump
        
    @property
    def Theta(self):
        base_pricer = self.Pricer(self.option_instance)
        base_price = base_pricer.option_price()
        
        # bump the spot price
        if self.method == 'one sided':  
            self.option_instance.expiry = self.option_instance.expiry + self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            bumped_price = bumped_pricer.option_price()
                   
            return (bumped_price - base_price)/ self.bump
        
        elif self.method == 'two sided':
            # bump up
            self.option_instance.expiry = self.option_instance.expiry + self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            up_price = bumped_pricer.option_price()
                   
            # bump down
            self.option_instance.expiry = self.option_instance.expiry - 2*self.bump
            
            bumped_pricer = self.Pricer(self.option_instance)
            down_price = bumped_pricer.option_price()
            
            return (up_price - down_price)/ 2*self.bump
            