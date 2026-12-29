"""
Program: unicode encode error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_unicode_encode_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: unicode encode error')
    print("Read the error, then compare the correction below.")
    try:
        text = "வணக்கம்"
        try:
            text.encode("ascii")
        except UnicodeEncodeError as error:
            print("Error:", type(error).__name__, "-", error.encoding)
        print("Fix:", text.encode("utf-8").decode("utf-8"))
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_unicode_encode_error()
