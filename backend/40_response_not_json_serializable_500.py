# Business Purpose: Serialize a backend response before returning it to a client.
# Error Explained: TypeError means the response contains an object JSON cannot encode.
# Example Input: payload = {"created": object()}
from http import HTTPStatus

import json

payload = {"created": object()}

try:
    result = json.dumps(payload)

except TypeError as error:
    print(f"Error: {type(error).__name__} - TypeError means the response contains an object JSON cannot encode.")
    print("HTTP response:", HTTPStatus.INTERNAL_SERVER_ERROR.value)
    result = json.dumps({"created": "2026-12-30"})
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: TypeError - TypeError means the response contains an object JSON cannot encode.
# HTTP response: 500
# Corrected result: {"created": "2026-12-30"}
# Backend operation completed.
