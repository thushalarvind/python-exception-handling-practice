# Business Purpose: Finish checkout after a payment provider response.
# Error Explained: RuntimeError represents a payment that the provider declined.
# Example Input: payment_status = "declined"
from http import HTTPStatus

payment_status = "declined"

def finish_payment(status):
    if status != "approved":
        raise RuntimeError("Payment was declined.")
    return "Order paid"

try:
    result = finish_payment(payment_status)

except RuntimeError as error:
    print(f"Error: {type(error).__name__} - RuntimeError represents a payment that the provider declined.")
    print("HTTP response:", HTTPStatus.PAYMENT_REQUIRED.value)
    result = finish_payment("approved")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: RuntimeError - RuntimeError represents a payment that the provider declined.
# HTTP response: 402
# Corrected result: Order paid
# Backend operation completed.
