"""
Program: Comparing complex values
Business purpose: Compare measurement values before choosing the larger one.
Error explained: TypeError happens because complex numbers do not have a natural greater-than order.
Example input: measurement = 2 + 1j
"""

def demonstrate_complex_order_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Comparing complex values")

    try:
        measurement = 2 + 1j
        result = measurement > 1
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because complex numbers do not have a natural greater-than order.")
        result = abs(measurement) > 1
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_complex_order_type_error()
