# Business Purpose: Decode a text upload before importing its rows.
# Error Explained: UnicodeDecodeError means the uploaded bytes are not valid UTF-8 text.
# Example Input: uploaded_bytes = b"\xff"
from http import HTTPStatus

uploaded_bytes = b"\xff"

try:
    result = uploaded_bytes.decode("utf-8")

except UnicodeDecodeError as error:
    print(f"Error: {type(error).__name__} - UnicodeDecodeError means the uploaded bytes are not valid UTF-8 text.")
    print("HTTP response:", HTTPStatus.BAD_REQUEST.value)
    result = b"student,score".decode("utf-8")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: UnicodeDecodeError - UnicodeDecodeError means the uploaded bytes are not valid UTF-8 text.
# HTTP response: 400
# Corrected result: student,score
# Backend operation completed.
