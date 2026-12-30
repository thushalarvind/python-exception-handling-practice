# Business Purpose: Keep the original database cause when reporting a service failure.
# Error Explained: Exception chaining preserves the original error for debugging while returning a safe backend message.
# Example Input: stored_value = "not-a-number"
from http import HTTPStatus

def read_balance(value):
    try:
        return int(value)
    except ValueError as original_error:
        raise RuntimeError("Could not read the account balance.") from original_error

stored_value = "not-a-number"

try:
    result = read_balance(stored_value)

except RuntimeError as error:
    print(f"Error: {type(error).__name__} - Exception chaining preserves the original error for debugging while returning a safe backend message.")
    print("HTTP response:", HTTPStatus.INTERNAL_SERVER_ERROR.value)
    print("Original cause:", type(error.__cause__).__name__)
    result = read_balance("250")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: RuntimeError - Exception chaining preserves the original error for debugging while returning a safe backend message.
# HTTP response: 500
# Original cause: ValueError
# Corrected result: 250
# Backend operation completed.
