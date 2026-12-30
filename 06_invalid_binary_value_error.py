# Business Purpose: Convert a binary code into its decimal value.
# Error Explained: ValueError happens when the text contains a digit that is not valid in base 2.
# Example Input: binary_text = "102"

try:
    binary_text = "102"
    result = int(binary_text, 2)
    print("Result:", result)

except ValueError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = int("1010", 2)
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ValueError: invalid literal for int() with base 2: '102'
# Corrected result: 10
# Program execution completed.
