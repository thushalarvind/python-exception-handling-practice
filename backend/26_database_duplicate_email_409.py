# Business Purpose: Insert a user while the database enforces unique email addresses.
# Error Explained: IntegrityError means the database rejected a duplicate email value.
# Example Input: email = "maya@example.com" already exists
from http import HTTPStatus

from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError

engine = create_engine("sqlite+pysqlite:///:memory:")
with engine.begin() as connection:
    connection.execute(text("CREATE TABLE users (email TEXT UNIQUE)"))
    connection.execute(text("INSERT INTO users VALUES (:email)"), {"email": "maya@example.com"})

def insert_duplicate():
    with engine.begin() as connection:
        connection.execute(text("INSERT INTO users VALUES (:email)"), {"email": "maya@example.com"})

try:
    result = insert_duplicate()

except IntegrityError as error:
    print(f"Error: {type(error).__name__} - IntegrityError means the database rejected a duplicate email value.")
    print("HTTP response:", HTTPStatus.CONFLICT.value)
    result = "Ask the user to sign in or choose another email"
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    engine.dispose()
    print("Backend operation completed.")

# Expected Output:
# Error: IntegrityError - IntegrityError means the database rejected a duplicate email value.
# HTTP response: 409
# Corrected result: Ask the user to sign in or choose another email
# Backend operation completed.
