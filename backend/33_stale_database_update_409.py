# Business Purpose: Update a record that another request changed first.
# Error Explained: StaleDataError means the row changed before this update could be saved.
# Example Input: another request updated the same record
from http import HTTPStatus

from sqlalchemy.orm.exc import StaleDataError

def update_record():
    raise StaleDataError("Record was changed by another request.")

try:
    result = update_record()

except StaleDataError as error:
    print(f"Error: {type(error).__name__} - StaleDataError means the row changed before this update could be saved.")
    print("HTTP response:", HTTPStatus.CONFLICT.value)
    result = "Reload the latest record before updating"
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: StaleDataError - StaleDataError means the row changed before this update could be saved.
# HTTP response: 409
# Corrected result: Reload the latest record before updating
# Backend operation completed.
