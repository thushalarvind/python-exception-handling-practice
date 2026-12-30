"""
Program: Subtracting a discount from a text price
Business purpose: Calculate the discounted product price.
Error explained: TypeError happens because subtraction requires numeric values.
Example input: price_text = "100", discount = 20
"""

def demonstrate_subtract_string_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Subtracting a discount from a text price")

    try:
        price_text = "100"
        discount = 20
        result = price_text - discount
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because subtraction requires numeric values.")
        result = float(price_text) - discount
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_subtract_string_type_error()
