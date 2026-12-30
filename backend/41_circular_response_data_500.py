# Business Purpose: Serialize nested response data without a circular reference.
# Error Explained: ValueError means JSON serialization detected a loop in the response object.
# Example Input: response data points back to itself
from http import HTTPStatus

import json

response_data = {}
response_data["self"] = response_data

try:
    result = json.dumps(response_data)

except ValueError as error:
    print(f"Error: {type(error).__name__} - ValueError means JSON serialization detected a loop in the response object.")
    print("HTTP response:", HTTPStatus.INTERNAL_SERVER_ERROR.value)
    result = json.dumps({"status": "ok"})
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: ValueError - ValueError means JSON serialization detected a loop in the response object.
# HTTP response: 500
# Corrected result: {"status": "ok"}
# Backend operation completed.
