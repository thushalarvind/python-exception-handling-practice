# Business Purpose: Read an employee age from text and convert it to a whole number.
# Error Explained: ValueError happens when int() receives text that is not a whole number.
# Example Input: age_text = "twenty"

try:
    age_text = "twenty"
    result = int(age_text)
    print("Result:", result)

except ValueError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = int("20")
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ValueError: invalid literal for int() with base 10: 'twenty'
# Corrected result: 20
# Program execution completed.
