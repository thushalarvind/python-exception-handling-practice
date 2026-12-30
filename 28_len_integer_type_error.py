# Business Purpose: Count the digits in an employee ID.
# Error Explained: TypeError happens because len() expects a sized collection, not an integer.
# Example Input: employee_id = 12345

employee_id = 12345

try:
    result = len(employee_id)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = len(str(employee_id))
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: object of type 'int' has no len()
# Corrected result: 5
# Program execution completed.
