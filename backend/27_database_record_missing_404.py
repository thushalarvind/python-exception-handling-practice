# Business Purpose: Find one customer row by ID.
# Error Explained: NoResultFound means the database query returned no matching customer.
# Example Input: requested_id = 105 is not stored
from http import HTTPStatus

from sqlalchemy import create_engine, text
from sqlalchemy.exc import NoResultFound

engine = create_engine("sqlite+pysqlite:///:memory:")
with engine.begin() as connection:
    connection.execute(text("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)"))
    connection.execute(text("INSERT INTO customers VALUES (101, 'Rahul')"))

def find_customer(customer_id):
    with engine.connect() as connection:
        return connection.execute(text("SELECT name FROM customers WHERE id = :id"), {"id": customer_id}).scalar_one()

try:
    result = find_customer(105)

except NoResultFound as error:
    print(f"Error: {type(error).__name__} - NoResultFound means the database query returned no matching customer.")
    print("HTTP response:", HTTPStatus.NOT_FOUND.value)
    with engine.begin() as connection:
        connection.execute(text("INSERT INTO customers VALUES (105, 'Maya')"))
    result = find_customer(105)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    engine.dispose()
    print("Backend operation completed.")

# Expected Output:
# Error: NoResultFound - NoResultFound means the database query returned no matching customer.
# HTTP response: 404
# Corrected result: Maya
# Backend operation completed.
