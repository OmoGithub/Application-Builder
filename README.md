# Crypto Trading Bot

This project is a cryptocurrency trading bot designed for high-growth strategies.

## Disclaimer

**Trading cryptocurrencies involves significant risk. The goal of turning $1.9 into $10,000 in one month is extremely aggressive and highly likely to result in the loss of the entire principal. This bot is for educational and experimental purposes only. Use it at your own risk.**

## Features

- Data fetching from major exchanges using `ccxt`.
- Backtesting engine to evaluate strategies.
- Support for multiple indicators (EMA, RSI, etc.).

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API keys (not included in the repository).

3. Run the bot:
   ```bash
   python main.py
   ```

## WhatsApp Automation

This bot can send trade notifications to WhatsApp using the Twilio API.

### Setup WhatsApp

1. Run the setup script:
   ```bash
   python src/utils/setup_whatsapp.py
   ```
2. Follow the prompts to enter your Twilio credentials and phone numbers.
3. When running the bot, add the `--notify` flag to enable notifications:
   ```bash
   python main.py --mode live --notify
   ```
