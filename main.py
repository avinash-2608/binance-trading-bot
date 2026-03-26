import os
import logging
from binance.client import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

# Setup logging
logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Connect to Binance Futures Testnet
client = Client(api_key, api_secret)
client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Request: {symbol} {side} {order_type} {quantity}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )

        else:
            print("Invalid order type")
            return

        print("\nOrder Successful ✅")
        print(order)

        logging.info(f"Response: {order}")

    except Exception as e:
        print("\nError ❌:", str(e))
        logging.error(str(e))


if __name__ == "__main__":
    print("=== Binance Trading Bot ===")

    symbol = input("Enter symbol (e.g., BTCUSDT): ").upper()
    side = input("Enter side (BUY/SELL): ").upper()
    order_type = input("Enter type (MARKET/LIMIT): ").upper()
    quantity = float(input("Enter quantity: "))

    price = None
    if order_type == "LIMIT":
        price = float(input("Enter price: "))

    place_order(symbol, side, order_type, quantity, price)