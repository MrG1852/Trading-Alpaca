import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.environ.get("APCA_API_BASE_URL", "https://paper-api.alpaca.markets")
KEY_ID = os.environ["APCA_API_KEY_ID"]
SECRET_KEY = os.environ["APCA_API_SECRET_KEY"]

HEADERS = {
    "APCA-API-KEY-ID": KEY_ID,
    "APCA-API-SECRET-KEY": SECRET_KEY,
}


def get_account():
    resp = requests.get(f"{BASE_URL}/v2/account", headers=HEADERS)
    resp.raise_for_status()
    return resp.json()


def buy_one_share(symbol="AAPL"):
    order = {
        "symbol": symbol,
        "qty": "1",
        "side": "buy",
        "type": "market",
        "time_in_force": "day",
    }
    resp = requests.post(f"{BASE_URL}/v2/orders", headers=HEADERS, json=order)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    account = get_account()
    print(f"Account {account['account_number']} status={account['status']} "
          f"buying_power={account['buying_power']}")

    order = buy_one_share("AAPL")
    print(f"Order submitted: id={order['id']} symbol={order['symbol']} "
          f"qty={order['qty']} side={order['side']} status={order['status']}")
