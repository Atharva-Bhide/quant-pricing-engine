class FinancialInstrument():
    
    def __init__(self, spot_price, strike_price, expiry, volatility, rate):
        self.spot_price = spot_price
        self.strike_price = strike_price
        self.expiry = expiry
        self.volatility = volatility
        self.rate = rate

    @property
    def describe(self):
        print(f"The instrument has spot {self.spot_price}, strike {self.strike_price}")
        return None

    # # volatility getter setter
    # def get_vol(self):
    #     return self.__volatility
    
    # def set_vol(self, vol):
    #     self.__volatility = vol
        
    # # rate getter setter
    # def get_rate(self):
    #     return self.__rate
    
    # def set_rate(self, r):
    #     self.__rate = r
    
    def __repr__(self):
        return f"The instrument has spot {self.spot_price}, strike {self.strike_price}"
    
# inst = FinancialInstrument(100, 110, 1.5, 0.14, 0.25)
# print(inst.set_vol(0.2))
# print(inst.get_vol())

class Option(FinancialInstrument):
    
    def __init__(self, spot_price, strike_price, expiry, volatility, rate, option_type = 'call'):
        super().__init__(spot_price, strike_price, expiry, volatility, rate)
        self.option_type = option_type
        
    def payoff(self, terminal_price):
        if self.option_type == 'call':
            return max(terminal_price- self.strike_price, 0)
        elif self.option_type == 'put':
            return max(self.strike_price - terminal_price, 0)
        else:
            print("Error in option type")
            return None
        
# op1 = Option(100, 110, 1, 0.2, 0.15, 'call')
# print(op1.payoff())

class DigitalOption(FinancialInstrument):
    
    def __init__(self, spot_price, strike_price, expiry, volatility, rate, option_type = 'call', payment = 1):
        super().__init__(spot_price, strike_price, expiry, volatility, rate)
        self.option_type = option_type
        self.payment = payment
        
    def payoff(self, terminal_price):
        if self.option_type == 'call':
            pay_out = self.payment if terminal_price >= self.strike_price else 0
            return pay_out
        elif self.option_type == 'put':
            pay_out = self.payment if terminal_price <= self.strike_price else 0
            return pay_out        
        else:
            print("Error in option type")
            return None
