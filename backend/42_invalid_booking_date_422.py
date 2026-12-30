# Business Purpose: Validate a booking date sent by a client.
# Error Explained: ValueError means the date text does not describe a real date.
# Example Input: date_text = "2026-02-30"
from http import HTTPStatus

from datetime import date

date_text = "2026-02-30"

try:
    result = date.fromisoformat(date_text)

except ValueError as error:
    print(f"Error: {type(error).__name__} - ValueError means the date text does not describe a real date.")
    print("HTTP response:", HTTPStatus.UNPROCESSABLE_ENTITY.value)
    result = date.fromisoformat("2026-02-28")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: ValueError - ValueError means the date text does not describe a real date.
# HTTP response: 422
# Corrected result: 2026-02-28
# Backend operation completed.
