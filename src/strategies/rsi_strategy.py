import pandas as pd

class BaseStrategy:
    def __init__(self, df):
        self.df = df

    def generate_signals(self):
        raise NotImplementedError

class RSIStrategy(BaseStrategy):
    def __init__(self, df, rsi_period=14, overbought=70, oversold=30):
        super().__init__(df)
        self.rsi_period = rsi_period
        self.overbought = overbought
        self.oversold = oversold

    def calculate_rsi(self):
        delta = self.df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=self.rsi_period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=self.rsi_period).mean()

        # Handle division by zero
        rs = gain / loss
        self.df['rsi'] = 100 - (100 / (1 + rs.fillna(0)))
        # Specifically handle where loss was zero and gain was not zero -> RSI 100
        self.df.loc[(loss == 0) & (gain > 0), 'rsi'] = 100
        # Specifically handle where loss was zero and gain was zero -> RSI 50 (or neutral)
        self.df.loc[(loss == 0) & (gain == 0), 'rsi'] = 50

    def generate_signals(self):
        self.calculate_rsi()
        self.df['signal'] = 0
        self.df.loc[self.df['rsi'] < self.oversold, 'signal'] = 1  # Buy
        self.df.loc[self.df['rsi'] > self.overbought, 'signal'] = -1 # Sell
        return self.df
