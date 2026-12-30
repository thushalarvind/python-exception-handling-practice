# Business Purpose: Find a student's department in a student record.
# Error Explained: KeyError happens when a dictionary is indexed with a key that is not present.
# Example Input: student = {"name": "Leela", "age": 19}

student = {"name": "Leela", "age": 19}

try:
    result = student["department"]

except KeyError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = student.get("department", "Not assigned")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: KeyError: 'department'
# Corrected result: Not assigned
# Program execution completed.
