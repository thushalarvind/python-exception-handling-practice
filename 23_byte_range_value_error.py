"""
Program: byte range value error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_byte_range_value_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: byte range value error')
    print("Read the error, then compare the correction below.")
    try:
        try:
            bytes([300])
        except ValueError as error:
            print("Error:", type(error).__name__, "-", error)
        print("Fix:", bytes([255]))
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_byte_range_value_error()
