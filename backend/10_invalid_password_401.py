# Business Purpose: Check credentials during sign-in.
# Error Explained: PermissionError means the supplied password did not match the account.
# Example Input: stored_password = "safe-pass"; supplied_password = "wrong"
from http import HTTPStatus

stored_password = "safe-pass"
supplied_password = "wrong"

def login(supplied, stored):
    if supplied != stored:
        raise PermissionError("Password did not match.")
    return "Login accepted"

try:
    result = login(supplied_password, stored_password)

except PermissionError as error:
    print(f"Error: {type(error).__name__} - PermissionError means the supplied password did not match the account.")
    print("HTTP response:", HTTPStatus.UNAUTHORIZED.value)
    result = login(stored_password, stored_password)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: PermissionError - PermissionError means the supplied password did not match the account.
# HTTP response: 401
# Corrected result: Login accepted
# Backend operation completed.
