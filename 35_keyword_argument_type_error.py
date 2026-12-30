# Business Purpose: Calculate a price after tax.
# Error Explained: TypeError happens when a call uses a keyword the function does not define.
# Example Input: amount = 100, tax_percent = 8

def price_after_tax(amount, tax_percent):
    return amount + amount * tax_percent / 100

amount = 100
tax_percent = 8

try:
    result = price_after_tax(amount=amount, tax_rate=tax_percent)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = price_after_tax(amount=amount, tax_percent=tax_percent)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: price_after_tax() got an unexpected keyword argument 'tax_rate'
# Corrected result: 108.0
# Program execution completed.
