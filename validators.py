def validate_side(side: str):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")


def validate_order_type(order_type: str):
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")


def validate_limit_price(order_type: str, price):
    if order_type == "LIMIT" and price is None:
        raise ValueError("LIMIT order requires price")
