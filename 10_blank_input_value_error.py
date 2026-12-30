# Business Purpose: Convert a form field into an employee age.
# Error Explained: ValueError happens because an empty string does not contain an integer.
# Example Input: age_text = ""

age_text = ""

try:
    result = int(age_text)

except ValueError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = int("18")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ValueError: invalid literal for int() with base 10: ''
# Corrected result: 18
# Program execution completed.
