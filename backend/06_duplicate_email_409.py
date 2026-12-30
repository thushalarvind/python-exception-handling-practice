# Business Purpose: Create an account while keeping email addresses unique.
# Error Explained: ValueError means an account already uses that email address.
# Example Input: email = "maya@example.com"
from http import HTTPStatus

registered_emails = {"maya@example.com"}

def create_account(email):
    if email in registered_emails:
        raise ValueError("Email is already registered.")
    return "Account created"

email = "maya@example.com"

try:
    result = create_account(email)

except ValueError as error:
    print(f"Error: {type(error).__name__} - ValueError means an account already uses that email address.")
    print("HTTP response:", HTTPStatus.CONFLICT.value)
    result = create_account("asha@example.com")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: ValueError - ValueError means an account already uses that email address.
# HTTP response: 409
# Corrected result: Account created
# Backend operation completed.
