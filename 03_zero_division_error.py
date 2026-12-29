"""
Program: zero division error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_zero_division_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: zero division error')
    print("Read the error, then compare the correction below.")
    try:
        numerator, divisor = 24, 0
        try:
            print(numerator / divisor)
        except ZeroDivisionError as error:
            print("Error:", type(error).__name__, "-", error)
        print("Fix:", numerator / 4)
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_zero_division_error()
