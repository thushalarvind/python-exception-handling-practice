# Business Purpose: Save a file only when the application account has write access.
# Error Explained: PermissionError means the storage location rejected the write operation.
# Example Input: upload account has read-only access
from http import HTTPStatus

def save_upload(can_write):
    if not can_write:
        raise PermissionError("Storage is read-only for this account.")
    return "Upload saved"

try:
    result = save_upload(False)

except PermissionError as error:
    print(f"Error: {type(error).__name__} - PermissionError means the storage location rejected the write operation.")
    print("HTTP response:", HTTPStatus.FORBIDDEN.value)
    result = save_upload(True)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: PermissionError - PermissionError means the storage location rejected the write operation.
# HTTP response: 403
# Corrected result: Upload saved
# Backend operation completed.
