"""
Program: unicode decode error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_unicode_decode_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: unicode decode error')
    print("Read the error, then compare the correction below.")
    try:
        invalid_bytes = bytes([255])
        try:
            invalid_bytes.decode("utf-8")
        except UnicodeDecodeError as error:
            print("Error:", type(error).__name__, "-", error.reason)
        print("Fix:", invalid_bytes.decode("utf-8", errors="replace"))
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_unicode_decode_error()
