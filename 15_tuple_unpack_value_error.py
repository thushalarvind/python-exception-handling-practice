"""
Program: tuple unpack value error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_tuple_unpack_value_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: tuple unpack value error')
    print("Read the error, then compare the correction below.")
    try:
        try:
            first, second = (10, 20, 30)
        except ValueError as error:
            print("Error:", type(error).__name__, "-", error)
        first, second, third = (10, 20, 30)
        print("Fix:", first, second, third)
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_tuple_unpack_value_error()
