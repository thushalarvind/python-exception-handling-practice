# Business Purpose: Convert a payment amount before charging a customer.
# Error Explained: InvalidOperation means Decimal could not parse the amount text.
# Example Input: amount_text = "ten"
from http import HTTPStatus

from decimal import Decimal, InvalidOperation

amount_text = "ten"

try:
    result = Decimal(amount_text)

except InvalidOperation as error:
    print(f"Error: {type(error).__name__} - InvalidOperation means Decimal could not parse the amount text.")
    print("HTTP response:", HTTPStatus.UNPROCESSABLE_ENTITY.value)
    result = Decimal("10.00")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: InvalidOperation - InvalidOperation means Decimal could not parse the amount text.
# HTTP response: 422
# Corrected result: 10.00
# Backend operation completed.
