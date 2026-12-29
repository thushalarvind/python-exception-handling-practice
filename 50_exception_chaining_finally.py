"""
Program: exception chaining finally
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_exception_chaining_finally() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: exception chaining finally')
    print("Read the error, then compare the correction below.")
    try:
        def parse_age(age_text):
            try:
                return int(age_text)
            except ValueError as original_error:
                raise ValueError("Age must use digits.") from original_error

        try:
            parse_age("many")
        except ValueError as error:
            print("Handled:", error)
            print("Original cause:", type(error.__cause__).__name__)
        finally:
            print("Conversion attempt finished.")
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_exception_chaining_finally()
