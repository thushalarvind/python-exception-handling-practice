# Business Purpose: Read a JSON request body sent by a client.
# Error Explained: JSONDecodeError means the request body is not valid JSON.
# Example Input: body = '{"name":'
from http import HTTPStatus

import json
body = '{"name":'

try:
    result = json.loads(body)

except json.JSONDecodeError as error:
    print(f"Error: {type(error).__name__} - JSONDecodeError means the request body is not valid JSON.")
    print("HTTP response:", HTTPStatus.BAD_REQUEST.value)
    result = json.loads('{"name": "Maya"}')
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: JSONDecodeError - JSONDecodeError means the request body is not valid JSON.
# HTTP response: 400
# Corrected result: {'name': 'Maya'}
# Backend operation completed.
