import math

class MarketMakerAS:
    def __init__(self, gamma, sigma, k, T):
        self.gamma = gamma   # Risk aversion
        self.sigma = sigma   # Asset volatility
        self.k = k           # Order arrival shape
        self.T = T           # End of trading day (time horizon)
        
        self.inventory = 0
        self.cash = 0.0
        
    def get_quotes(self, current_time, mid_price):
        time_left = self.T - current_time
        
        # 1. Calculate Reservation Price
        reservation_price = mid_price - (self.inventory * self.gamma * (self.sigma ** 2) * time_left)
        
        # 2. Calculate Optimal Spread
        spread = (self.gamma * (self.sigma ** 2) * time_left) + \
                 ((2 / self.gamma) * math.log(1 + (self.gamma / self.k)))
                 
        # 3. Set Bid and Ask
        optimal_bid = reservation_price - (spread / 2)
        optimal_ask = reservation_price + (spread / 2)
        
        return optimal_bid, optimal_ask

    def update_pnl(self, execution_price, side, qty):
        if side == "BUY":
            self.inventory += qty
            self.cash -= (execution_price * qty)
        else:
            self.inventory -= qty
            self.cash += (execution_price * qty)

    def current_pnl(self, mid_price):
        # Mark-to-market PnL
        return self.cash + (self.inventory * mid_price)