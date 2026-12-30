"""
Program: Creating a byte with an invalid value
Business purpose: Store character codes in a byte sequence.
Error explained: ValueError happens because each byte must be between 0 and 255.
Example input: code_points = [72, 300]
"""

def demonstrate_byte_range_value_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Creating a byte with an invalid value")

    try:
        code_points = [72, 300]
        result = bytes(code_points)
        print("Result:", result)

    except ValueError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ValueError happens because each byte must be between 0 and 255.")
        result = bytes([72, 255])
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_byte_range_value_error()
