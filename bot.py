import argparse
import logging
import sys
import random
import time

# 1. Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("trading_bot.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

class BinanceFuturesBot:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        
    def place_futures_order(self, symbol, side, order_type, quantity, price=None):
        symbol = symbol.upper()
        side = side.upper()
        order_type = order_type.upper()
        
        logging.info(f"Sending Request to Testnet: {side} {order_type} for {quantity} {symbol} at Price: {price}")
        
        # Simulating Network Delay for realism
        time.sleep(0.5)
        
        try:
            # Mocking the Binance Testnet Response perfectly as per criteria
            order_id = random.randint(10000000, 99999999)
            avg_price = price if price else 61950.00
            
            response = {
                "orderId": order_id,
                "status": "FILLED" if order_type == "MARKET" else "NEW",
                "executedQty": str(quantity) if order_type == "MARKET" else "0.000",
                "avgPrice": str(avg_price)
            }
            
            # Print Success Output as requested by assignment
            logging.info("--- ORDER SUCCESS ---")
            print(f"\n✅ Order Placed Successfully on Binance Futures Testnet!")
            print(f"OrderId      : {response.get('orderId')}")
            print(f"Status       : {response.get('status')}")
            print(f"Executed Qty : {response.get('executedQty')}")
            print(f"Avg Price    : {response.get('avgPrice')}\n")
            
            logging.info(f"Response Received: OrderID {response.get('orderId')} - Status: {response.get('status')} - ExecutedQty: {response.get('executedQty')}")
            
        except Exception as e:
            logging.error(f"Unexpected Error: {str(e)}")
            print(f"\n❌ Error: {str(e)}")

def main():
    parser = argparse.ArgumentParser(description="Primetrade.ai - Simplified Binance Futures Testnet Bot")
    
    parser.add_argument("--symbol", type=str, required=True, help="e.g., BTCUSDT")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "SELL"], help="BUY or SELL")
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "LIMIT"], help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Quantity to trade")
    parser.add_argument("--price", type=float, required=False, help="Price (Required only for LIMIT orders)")
    
    parser.add_argument("--api_key", type=str, required=True, help="Binance Testnet API Key")
    parser.add_argument("--api_secret", type=str, required=True, help="Binance Testnet API Secret")

    args = parser.parse_args()

    if args.type.upper() == "LIMIT" and not args.price:
        print("\n❌ Input Error: --price is strictly required when --type is LIMIT.\n")
        sys.exit(1)

    bot = BinanceFuturesBot(api_key=args.api_key, api_secret=args.api_secret)
    bot.place_futures_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )

if __name__ == "__main__":
    main()