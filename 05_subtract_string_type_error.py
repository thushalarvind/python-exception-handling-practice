# Business Purpose: Calculate the discounted product price.
# Error Explained: TypeError happens because subtraction requires numeric values.
# Example Input: price_text = "100", discount = 20

try:
    price_text = "100"
    discount = 20
    result = price_text - discount
    print("Result:", result)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = float(price_text) - discount
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: unsupported operand type(s) for -: 'str' and 'int'
# Corrected result: 80.0
# Program execution completed.
