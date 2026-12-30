# Business Purpose: Pass a supported value into a database statement.
# Error Explained: StatementError means SQLAlchemy could not process a statement parameter.
# Example Input: age parameter contains "twenty"
from http import HTTPStatus

from sqlalchemy.exc import StatementError

def save_age(age):
    if not isinstance(age, int):
        raise StatementError(
            "Age must be an integer.",
            "INSERT INTO students (age) VALUES (:age)",
            {"age": age},
            TypeError("invalid age"),
        )
    return age

age = "twenty"

try:
    result = save_age(age)

except StatementError as error:
    print(f"Error: {type(error).__name__} - StatementError means SQLAlchemy could not process a statement parameter.")
    print("HTTP response:", HTTPStatus.BAD_REQUEST.value)
    result = save_age(20)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: StatementError - StatementError means SQLAlchemy could not process a statement parameter.
# HTTP response: 400
# Corrected result: 20
# Backend operation completed.
