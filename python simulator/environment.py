import numpy as np

class MarketEnvironment:
    def __init__(self, S0, mu, sigma, dt):
        self.S = S0          # Initial price
        self.mu = mu         # Drift (expected return)
        self.sigma = sigma   # Volatility
        self.dt = dt         # Time step

    def next_step(self):
        # GBM Formula: dS = mu*S*dt + sigma*S*dW
        dW = np.random.normal(0, np.sqrt(self.dt))
        dS = self.mu * self.S * self.dt + self.sigma * self.S * dW
        self.S += dS
        return self.S