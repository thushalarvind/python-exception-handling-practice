# Business Purpose: Store employee names in an immutable tuple and try to add one more name.
# Error Explained: AttributeError happens because tuples do not provide an append() method.
# Example Input: employees = ("Rahul", "Priya", "Amit"), new_employee = "Sneha"

try:
    employees = ("Rahul", "Priya", "Amit")
    new_employee = "Sneha"
    result = employees.append(new_employee)
    print("Result:", result)

except AttributeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    employees = employees + (new_employee,)
    result = employees
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: AttributeError: 'tuple' object has no attribute 'append'
# Corrected result: ('Rahul', 'Priya', 'Amit', 'Sneha')
# Program execution completed.
