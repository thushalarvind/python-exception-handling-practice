"""
Program: Converting invalid text to a decimal
Business purpose: Read a payment amount accurately for a fee receipt.
Error explained: InvalidOperation happens when Decimal cannot parse the supplied text.
Example input: amount_text = "twelve"
"""

def demonstrate_decimal_invalid_operation() -> None:
    """Run this one small classroom example."""
    print("Practice: Converting invalid text to a decimal")

    try:
        from decimal import Decimal, InvalidOperation
        amount_text = "twelve"
        result = Decimal(amount_text)
        print("Result:", result)

    except InvalidOperation as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: InvalidOperation happens when Decimal cannot parse the supplied text.")
        result = Decimal("12.00")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_decimal_invalid_operation()
