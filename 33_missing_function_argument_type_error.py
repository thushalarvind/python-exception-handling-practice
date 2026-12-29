"""
Program: missing function argument type error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_missing_function_argument_type_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: missing function argument type error')
    print("Read the error, then compare the correction below.")
    try:
        def add(first_number, second_number):
            return first_number + second_number

        try:
            add(10)
        except TypeError as error:
            print("Error:", type(error).__name__, "-", error)
        print("Fix:", add(10, 20))
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_missing_function_argument_type_error()
