# Business Purpose: Read the authorization token from request headers.
# Error Explained: KeyError means the client did not send the Authorization header.
# Example Input: headers = {}
from http import HTTPStatus

headers = {}

try:
    result = headers["Authorization"]

except KeyError as error:
    print(f"Error: {type(error).__name__} - KeyError means the client did not send the Authorization header.")
    print("HTTP response:", HTTPStatus.UNAUTHORIZED.value)
    headers["Authorization"] = "Bearer demo-token"
    result = headers["Authorization"]
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: KeyError - KeyError means the client did not send the Authorization header.
# HTTP response: 401
# Corrected result: Bearer demo-token
# Backend operation completed.
