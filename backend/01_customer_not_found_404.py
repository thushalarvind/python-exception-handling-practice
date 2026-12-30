# Business Purpose: Find a customer by ID in a GET endpoint.
# Error Explained: KeyError means the requested customer ID is not stored.
# Example Input: customers = {101: "Rahul"}; requested_id = 105
from http import HTTPStatus

customers = {101: "Rahul"}
requested_id = 105

try:
    result = customers[requested_id]

except KeyError as error:
    print(f"Error: {type(error).__name__} - KeyError means the requested customer ID is not stored.")
    print("HTTP response:", HTTPStatus.NOT_FOUND.value)
    result = customers.get(101, "Customer not found")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: KeyError - KeyError means the requested customer ID is not stored.
# HTTP response: 404
# Corrected result: Rahul
# Backend operation completed.
