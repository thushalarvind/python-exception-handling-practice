# Business Purpose: Count the digits in an employee ID.
# Error Explained: TypeError happens because len() expects a sized collection, not an integer.
# Example Input: employee_id = 12345

try:
    employee_id = 12345
    result = len(employee_id)
    print("Result:", result)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = len(str(employee_id))
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: object of type 'int' has no len()
# Corrected result: 5
# Program execution completed.
