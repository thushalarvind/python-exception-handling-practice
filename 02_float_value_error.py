"""
Program: Converting text to a decimal number
Business purpose: Convert a product price entered as text into a decimal number.
Error explained: ValueError happens when float() receives text that is not a valid number.
Example input: price_text = "ten rupees"
"""

def demonstrate_float_value_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Converting text to a decimal number")

    try:
        price_text = "ten rupees"
        result = float(price_text)
        print("Result:", result)

    except ValueError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ValueError happens when float() receives text that is not a valid number.")
        result = float("10.50")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_float_value_error()
