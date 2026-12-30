# Business Purpose: Cancel an order only while it is pending.
# Error Explained: ValueError means the order has shipped and cannot be cancelled.
# Example Input: order_state = "shipped"
from http import HTTPStatus

order_state = "shipped"

def cancel_order(state):
    if state != "pending":
        raise ValueError("Only pending orders can be cancelled.")
    return "Order cancelled"

try:
    result = cancel_order(order_state)

except ValueError as error:
    print(f"Error: {type(error).__name__} - ValueError means the order has shipped and cannot be cancelled.")
    print("HTTP response:", HTTPStatus.CONFLICT.value)
    result = cancel_order("pending")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: ValueError - ValueError means the order has shipped and cannot be cancelled.
# HTTP response: 409
# Corrected result: Order cancelled
# Backend operation completed.
