# Business Purpose: Reject uploads larger than the service limit.
# Error Explained: ValueError means the uploaded file is bigger than the allowed size.
# Example Input: file_size = 9000000; max_size = 5000000
from http import HTTPStatus

def check_upload_size(file_size, max_size):
    if file_size > max_size:
        raise ValueError("Upload is too large.")
    return file_size

file_size = 9000000
max_size = 5000000

try:
    result = check_upload_size(file_size, max_size)

except ValueError as error:
    print(f"Error: {type(error).__name__} - ValueError means the uploaded file is bigger than the allowed size.")
    print("HTTP response:", HTTPStatus.REQUEST_ENTITY_TOO_LARGE.value)
    result = check_upload_size(4000000, max_size)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: ValueError - ValueError means the uploaded file is bigger than the allowed size.
# HTTP response: 413
# Corrected result: 4000000
# Backend operation completed.
