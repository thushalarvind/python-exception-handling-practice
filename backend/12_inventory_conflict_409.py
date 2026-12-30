# Business Purpose: Reserve stock for a customer order.
# Error Explained: ValueError means the requested quantity is greater than available stock.
# Example Input: available = 2; requested = 5
from http import HTTPStatus

def reserve_stock(available, requested):
    if requested > available:
        raise ValueError("Not enough stock.")
    return available - requested

available = 2
requested = 5

try:
    result = reserve_stock(available, requested)

except ValueError as error:
    print(f"Error: {type(error).__name__} - ValueError means the requested quantity is greater than available stock.")
    print("HTTP response:", HTTPStatus.CONFLICT.value)
    result = reserve_stock(available, 1)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: ValueError - ValueError means the requested quantity is greater than available stock.
# HTTP response: 409
# Corrected result: 1
# Backend operation completed.
