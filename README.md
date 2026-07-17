# Trading-Alpaca

Minimal script to test connectivity to Alpaca's paper trading API by buying
1 share of AAPL.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# edit .env and fill in your Alpaca paper API key/secret
```

## Run

```bash
python buy_aapl.py
```

This will print your paper account status/buying power, then submit a market
order to buy 1 share of AAPL and print the order confirmation.

Uses Alpaca's paper trading endpoint (`https://paper-api.alpaca.markets`) —
no real money involved.
