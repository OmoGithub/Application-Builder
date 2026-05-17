from src.utils.data_loader import fetch_ohlcv
from src.strategies.rsi_strategy import RSIStrategy
from src.engine.trading_engine import Engine

def backtest_strategy(symbol, timeframe, limit):
    print(f"Starting backtest for {symbol} on {timeframe} timeframe...")

    # 1. Fetch data
    df = fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)

    # 2. Apply strategy
    strategy = RSIStrategy(df)
    df_with_signals = strategy.generate_signals()

    # 3. Run engine
    engine = Engine(initial_balance=1.9)
    final_balance = engine.run_backtest(df_with_signals)

    print(f"\nBacktest complete.")
    print(f"Initial Balance: $1.9")
    print(f"Final Balance: ${final_balance:.2f}")

    if final_balance >= 10000:
        print("GOAL REACHED! $10,000 attained.")
    else:
        print(f"Goal not reached. Need ${10000 - final_balance:.2f} more.")

if __name__ == "__main__":
    # Test with a volatile asset and small timeframe for more trades
    backtest_strategy('SOL/USD', timeframe='5m', limit=500)
