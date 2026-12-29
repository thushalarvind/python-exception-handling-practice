"""
Program: boolean not iterable type error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_boolean_not_iterable_type_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: boolean not iterable type error')
    print("Read the error, then compare the correction below.")
    try:
        try:
            for item in True:
                print(item)
        except TypeError as error:
            print("Error:", type(error).__name__, "-", error)
        for item in [True]:
            print("Fix: list item =", item)
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_boolean_not_iterable_type_error()
