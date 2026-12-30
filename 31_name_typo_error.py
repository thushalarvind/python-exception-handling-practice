# Business Purpose: Print the total marks recorded for a student.
# Error Explained: NameError happens when Python cannot find the requested variable.
# Example Input: total_marks = 96

try:
    total_marks = 96
    result = total_makrs
    print("Result:", result)

except NameError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = total_marks
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: NameError: name 'total_makrs' is not defined
# Corrected result: 96
# Program execution completed.
