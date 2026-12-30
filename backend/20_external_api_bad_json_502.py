# Business Purpose: Decode JSON returned by a shipping provider.
# Error Explained: JSONDecodeError means the external response body is not valid JSON.
# Example Input: response body = "service unavailable"
from http import HTTPStatus

import requests

response = requests.Response()
response.status_code = 200
response._content = b"service unavailable"

try:
    result = response.json()

except requests.exceptions.JSONDecodeError as error:
    print(f"Error: {type(error).__name__} - JSONDecodeError means the external response body is not valid JSON.")
    print("HTTP response:", HTTPStatus.BAD_GATEWAY.value)
    response._content = b'{"status": "ready"}'
    result = response.json()
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: JSONDecodeError - JSONDecodeError means the external response body is not valid JSON.
# HTTP response: 502
# Corrected result: {'status': 'ready'}
# Backend operation completed.
