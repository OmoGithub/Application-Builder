class Engine:
    def __init__(self, initial_balance=1.9, fee_rate=0.001):
        self.balance = initial_balance
        self.position = 0
        self.entry_price = 0
        self.fee_rate = fee_rate # Default 0.1% fee

    def execute_trade(self, signal, price, timestamp):
        if signal == 1 and self.position == 0:  # Buy
            # Deduct fee from balance before buying
            effective_balance = self.balance * (1 - self.fee_rate)
            if effective_balance <= 0:
                print(f"[{timestamp}] Insufficient balance for fee.")
                return

            self.position = effective_balance / price
            self.entry_price = price
            self.balance = 0
            print(f"[{timestamp}] BUY at {price}. Position: {self.position:.6f}")
        elif signal == -1 and self.position > 0:  # Sell
            gross_proceeds = self.position * price
            self.balance = gross_proceeds * (1 - self.fee_rate)
            print(f"[{timestamp}] SELL at {price}. Balance: {self.balance:.4f}")
            self.position = 0
            self.entry_price = 0

    def run_backtest(self, df):
        for index, row in df.iterrows():
            if row['signal'] != 0:
                self.execute_trade(row['signal'], row['close'], row['timestamp'])

        # Final liquidation
        if self.position > 0:
            self.balance = self.position * df.iloc[-1]['close']
            self.position = 0
            print(f"Final Liquidation. Balance: {self.balance}")

        return self.balance
