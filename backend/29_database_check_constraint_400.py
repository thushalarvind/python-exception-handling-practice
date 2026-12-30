# Business Purpose: Save a non-negative payment amount in the database.
# Error Explained: IntegrityError means a database CHECK constraint rejected the negative amount.
# Example Input: amount = -25
from http import HTTPStatus

from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError

engine = create_engine("sqlite+pysqlite:///:memory:")
with engine.begin() as connection:
    connection.execute(text("CREATE TABLE payments (amount INTEGER CHECK (amount >= 0))"))

def save_payment(amount):
    with engine.begin() as connection:
        connection.execute(text("INSERT INTO payments VALUES (:amount)"), {"amount": amount})
    return amount

try:
    result = save_payment(-25)

except IntegrityError as error:
    print(f"Error: {type(error).__name__} - IntegrityError means a database CHECK constraint rejected the negative amount.")
    print("HTTP response:", HTTPStatus.BAD_REQUEST.value)
    result = save_payment(25)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    engine.dispose()
    print("Backend operation completed.")

# Expected Output:
# Error: IntegrityError - IntegrityError means a database CHECK constraint rejected the negative amount.
# HTTP response: 400
# Corrected result: 25
# Backend operation completed.
