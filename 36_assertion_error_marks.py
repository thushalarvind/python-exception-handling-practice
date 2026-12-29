"""
Program: assertion error marks
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_assertion_error_marks() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: assertion error marks')
    print("Read the error, then compare the correction below.")
    try:
        marks = -1
        try:
            assert marks >= 0, "Marks cannot be negative."
        except AssertionError as error:
            print("Error:", type(error).__name__, "-", error)
        if marks < 0:
            print("Fix: reject negative marks before saving.")
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_assertion_error_marks()
