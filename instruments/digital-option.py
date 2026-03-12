class DigitalOption():
    
    def __init__(self, strike_price, expiry, option_type = 'call', fixed_pay = 100):
        self.strike_price = strike_price
        self.expiry = expiry
        self.option_type = option_type
        self.fixed_pay = fixed_pay

    @property
    def describe(self):
        print(f"The instrument has spot {self.spot_price}, strike {self.strike_price}")
        return None
        
    def payoff(self, S):
        if self.option_type == "call":
            if S >= self.strike_price:
                return self.fixed_pay
            else:
                return 0
        else:
            if S <= self.strike_price:
                return self.fixed_pay
            else:
                return 0
