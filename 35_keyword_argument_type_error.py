"""
Program: Using the wrong keyword argument name
Business purpose: Calculate a price after tax.
Error explained: TypeError happens when a call uses a keyword the function does not define.
Example input: amount = 100, tax_percent = 8
"""

def demonstrate_keyword_argument_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Using the wrong keyword argument name")

    try:
        def price_after_tax(amount, tax_percent):
            return amount + amount * tax_percent / 100

        amount = 100
        tax_percent = 8
        result = price_after_tax(amount=amount, tax_rate=tax_percent)
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens when a call uses a keyword the function does not define.")
        result = price_after_tax(amount=amount, tax_percent=tax_percent)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_keyword_argument_type_error()
