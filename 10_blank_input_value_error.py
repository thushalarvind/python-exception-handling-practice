# Business Purpose: Convert a form field into an employee age.
# Error Explained: ValueError happens because an empty string does not contain an integer.
# Example Input: age_text = ""

try:
    age_text = ""
    result = int(age_text)
    print("Result:", result)

except ValueError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = int("18")
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ValueError: invalid literal for int() with base 10: ''
# Corrected result: 18
# Program execution completed.
