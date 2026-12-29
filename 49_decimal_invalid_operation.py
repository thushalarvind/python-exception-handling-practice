"""
Program: decimal invalid operation
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_decimal_invalid_operation() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: decimal invalid operation')
    print("Read the error, then compare the correction below.")
    try:
        from decimal import Decimal, InvalidOperation

        try:
            Decimal("ten rupees")
        except InvalidOperation:
            print("Error: InvalidOperation — amount is not numeric.")
        amount = Decimal("10.50")
        print("Fix:", amount)
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_decimal_invalid_operation()
