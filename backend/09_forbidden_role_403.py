# Business Purpose: Allow only an administrator to remove a user.
# Error Explained: PermissionError means this signed-in user does not have the required role.
# Example Input: user_role = "viewer"
from http import HTTPStatus

def remove_user(role):
    if role != "admin":
        raise PermissionError("Admin role is required.")
    return "User removed"

user_role = "viewer"

try:
    result = remove_user(user_role)

except PermissionError as error:
    print(f"Error: {type(error).__name__} - PermissionError means this signed-in user does not have the required role.")
    print("HTTP response:", HTTPStatus.FORBIDDEN.value)
    result = remove_user("admin")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: PermissionError - PermissionError means this signed-in user does not have the required role.
# HTTP response: 403
# Corrected result: User removed
# Backend operation completed.
