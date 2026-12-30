# Business Purpose: Accept only JSON request bodies for this endpoint.
# Error Explained: ValueError means the request used a content type this endpoint does not accept.
# Example Input: content_type = "text/plain"
from http import HTTPStatus

def check_content_type(value):
    if value != "application/json":
        raise ValueError("This endpoint accepts JSON only.")
    return value

content_type = "text/plain"

try:
    result = check_content_type(content_type)

except ValueError as error:
    print(f"Error: {type(error).__name__} - ValueError means the request used a content type this endpoint does not accept.")
    print("HTTP response:", HTTPStatus.UNSUPPORTED_MEDIA_TYPE.value)
    result = check_content_type("application/json")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: ValueError - ValueError means the request used a content type this endpoint does not accept.
# HTTP response: 415
# Corrected result: application/json
# Backend operation completed.
