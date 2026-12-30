# Business Purpose: Read a payment amount accurately for a fee receipt.
# Error Explained: InvalidOperation happens when Decimal cannot parse the supplied text.
# Example Input: amount_text = "twelve"

try:
    from decimal import Decimal, InvalidOperation
    amount_text = "twelve"
    result = Decimal(amount_text)
    print("Result:", result)

except InvalidOperation as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = Decimal("12.00")
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: InvalidOperation: [<class 'decimal.ConversionSyntax'>]
# Corrected result: 12.00
# Program execution completed.
