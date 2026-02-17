import argparse
import os
from bot.client import BinanceFuturesClient
from bot.validators import validate_side, validate_order_type, validate_limit_price
from bot.orders import format_order_response
from bot.logging_config import setup_logging


def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    validate_side(args.side)
    validate_order_type(args.type)
    validate_limit_price(args.type, args.price)

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise EnvironmentError("Set BINANCE_API_KEY and BINANCE_API_SECRET")

    client = BinanceFuturesClient(api_key, api_secret)

    print("\nOrder Request Summary")
    print("---------------------")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")
    print(f"Price: {args.price}")

    response = client.place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )

    print("\nOrder Response")
    print("--------------")
    print(format_order_response(response))


if __name__ == "__main__":
    main()
