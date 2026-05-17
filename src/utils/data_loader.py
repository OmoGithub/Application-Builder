import ccxt
import pandas as pd

def fetch_ohlcv(symbol, timeframe='1h', limit=100, exchange_name='kraken'):
    """
    Fetches OHLCV data from a given exchange.
    """
    exchange_class = getattr(ccxt, exchange_name)
    exchange = exchange_class()

    ohlcv = exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)

    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    return df

if __name__ == "__main__":
    # Test fetching data
    try:
        df = fetch_ohlcv('BTC/USDT', limit=10)
        print(df.head())
    except Exception as e:
        print(f"Error: {e}")
