import numpy as np

class GBMModel:
    def __init__(self, r, sigma):
        self.r = r
        self.sigma = sigma
        
    def drift(self, S, t):
        return self.r * S

    def diffusion(self, S, t):
        return self.sigma * S

    def evolve(self, S, dt, Z):
        return S * np.exp((self.r - 0.5*self.sigma**2)*dt + self.sigma*np.sqrt(dt)*Z)


