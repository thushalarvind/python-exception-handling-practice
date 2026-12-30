# Business Purpose: Check an HTTP response from a shipping provider.
# Error Explained: HTTPError means the external server returned an unsuccessful status.
# Example Input: provider_status = 503
from http import HTTPStatus

import requests

response = requests.Response()
response.status_code = 503
response.url = "https://shipping.example/status"

try:
    result = response.raise_for_status()

except requests.exceptions.HTTPError as error:
    print(f"Error: {type(error).__name__} - HTTPError means the external server returned an unsuccessful status.")
    print("HTTP response:", HTTPStatus.SERVICE_UNAVAILABLE.value)
    response.status_code = 200
    result = "Shipping provider is available"
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: HTTPError - HTTPError means the external server returned an unsuccessful status.
# HTTP response: 503
# Corrected result: Shipping provider is available
# Backend operation completed.
