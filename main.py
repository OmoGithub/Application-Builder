import time
import argparse
import os
from dotenv import load_dotenv
from src.utils.data_loader import fetch_ohlcv
from src.strategies.rsi_strategy import RSIStrategy
from src.engine.trading_engine import Engine

def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Crypto Trading Bot")
    parser.add_argument("--symbol", default="BTC/USDT", help="Symbol to trade")
    parser.add_argument("--timeframe", default="1h", help="Timeframe for strategy")
    parser.add_argument("--mode", choices=["backtest", "live"], default="backtest", help="Trading mode")

    args = parser.parse_args()

    if args.mode == "backtest":
        print(f"Running backtest for {args.symbol}...")
        df = fetch_ohlcv(args.symbol, timeframe=args.timeframe, limit=500)
        strategy = RSIStrategy(df)
        df = strategy.generate_signals()
        engine = Engine(initial_balance=1.9)
        final_balance = engine.run_backtest(df)
        print(f"Final Balance: ${final_balance:.2f}")
    elif args.mode == "live":
        print("Live trading mode initialized. (SIMULATED)")
        # In a real scenario, this would loop and fetch data periodically
        # and use an exchange with API keys for execution.
        print("Error: API keys not configured. Simulation only.")
        df = fetch_ohlcv(args.symbol, timeframe=args.timeframe, limit=50)
        strategy = RSIStrategy(df)
        df = strategy.generate_signals()
        latest_signal = df.iloc[-1]['signal']
        print(f"Latest signal for {args.symbol}: {latest_signal}")

if __name__ == "__main__":
    main()
