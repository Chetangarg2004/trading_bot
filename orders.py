def format_order_response(response: dict) -> str:
    return f"""
Order ID: {response.get('orderId')}
Status: {response.get('status')}
Executed Quantity: {response.get('executedQty')}
Average Price: {response.get('avgPrice')}
"""
