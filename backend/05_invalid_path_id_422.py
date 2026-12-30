# Business Purpose: Convert an ID from a URL path before looking it up.
# Error Explained: ValueError means the path ID cannot be converted to an integer.
# Example Input: customer_id_text = "abc"
from http import HTTPStatus

customer_id_text = "abc"

try:
    result = int(customer_id_text)

except ValueError as error:
    print(f"Error: {type(error).__name__} - ValueError means the path ID cannot be converted to an integer.")
    print("HTTP response:", HTTPStatus.UNPROCESSABLE_ENTITY.value)
    result = int("101")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: ValueError - ValueError means the path ID cannot be converted to an integer.
# HTTP response: 422
# Corrected result: 101
# Backend operation completed.
