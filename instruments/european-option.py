class EuropeanOption():
    
# =============================================================================
# European style option    
# =============================================================================
    
    def __init__(self, strike_price, expiry, option_type = 'call'):
        self.strike_price = strike_price
        self.expiry = expiry
        self.option_type = option_type

    @property
    def describe(self):
        print(f"The instrument has spot {self.spot_price}, strike {self.strike_price}")
        return None
        
    def payoff(self, S):
        if self.option_type == "call":
            return max(S - self.strike, 0)
        else:
            return max(self.strike - S, 0)