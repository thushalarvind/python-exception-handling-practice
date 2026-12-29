"""
Program: invalid date value error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_invalid_date_value_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: invalid date value error')
    print("Read the error, then compare the correction below.")
    try:
        from datetime import datetime

        try:
            datetime.strptime("31-02-2025", "%d-%m-%Y")
        except ValueError as error:
            print("Error:", type(error).__name__, "-", error)
        date_value = datetime.strptime("28-02-2025", "%d-%m-%Y")
        print("Fix:", date_value.date())
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_invalid_date_value_error()
