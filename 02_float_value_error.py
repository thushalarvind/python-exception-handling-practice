# Business Purpose: Convert a product price entered as text into a decimal number.
# Error Explained: ValueError happens when float() receives text that is not a valid number.
# Example Input: price_text = "ten rupees"

try:
    price_text = "ten rupees"
    result = float(price_text)
    print("Result:", result)

except ValueError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = float("10.50")
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ValueError: could not convert string to float: 'ten rupees'
# Corrected result: 10.5
# Program execution completed.
