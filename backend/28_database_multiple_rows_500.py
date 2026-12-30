# Business Purpose: Read one active configuration value from the database.
# Error Explained: MultipleResultsFound means a query expected one row but matched more than one.
# Example Input: two active configuration rows exist
from http import HTTPStatus

from sqlalchemy import create_engine, text
from sqlalchemy.exc import MultipleResultsFound

engine = create_engine("sqlite+pysqlite:///:memory:")
with engine.begin() as connection:
    connection.execute(text("CREATE TABLE settings (value TEXT, active INTEGER)"))
    connection.execute(text("INSERT INTO settings VALUES ('A', 1), ('B', 1)"))

def read_one_setting():
    with engine.connect() as connection:
        return connection.execute(text("SELECT value FROM settings WHERE active = 1")).scalar_one()

try:
    result = read_one_setting()

except MultipleResultsFound as error:
    print(f"Error: {type(error).__name__} - MultipleResultsFound means a query expected one row but matched more than one.")
    print("HTTP response:", HTTPStatus.INTERNAL_SERVER_ERROR.value)
    with engine.connect() as connection:
        result = connection.execute(text("SELECT value FROM settings WHERE active = 1")).scalars().first()
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    engine.dispose()
    print("Backend operation completed.")

# Expected Output:
# Error: MultipleResultsFound - MultipleResultsFound means a query expected one row but matched more than one.
# HTTP response: 500
# Corrected result: A
# Backend operation completed.
