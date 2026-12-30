# Business Purpose: Verify a webhook before trusting its payment data.
# Error Explained: PermissionError means the received signature does not match the expected signature.
# Example Input: received_signature = "wrong"
from http import HTTPStatus

import hmac

expected_signature = "abc123"
received_signature = "wrong"

def verify_signature(expected, received):
    if not hmac.compare_digest(expected, received):
        raise PermissionError("Webhook signature is invalid.")
    return "Signature verified"

try:
    result = verify_signature(expected_signature, received_signature)

except PermissionError as error:
    print(f"Error: {type(error).__name__} - PermissionError means the received signature does not match the expected signature.")
    print("HTTP response:", HTTPStatus.FORBIDDEN.value)
    result = verify_signature(expected_signature, expected_signature)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: PermissionError - PermissionError means the received signature does not match the expected signature.
# HTTP response: 403
# Corrected result: Signature verified
# Backend operation completed.
