# Business Purpose: Make a student's name uppercase for a report.
# Error Explained: AttributeError happens because the requested method name does not exist.
# Example Input: student_name = "Anu"

student_name = "Anu"

try:
    result = student_name.uppercase()

except AttributeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = student_name.upper()
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: AttributeError: 'str' object has no attribute 'uppercase'
# Corrected result: ANU
# Program execution completed.
