"""
Program: string assignment type error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_string_assignment_type_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: string assignment type error')
    print("Read the error, then compare the correction below.")
    try:
        word = "cat"
        try:
            word[0] = "b"
        except TypeError as error:
            print("Error:", type(error).__name__, "-", error)
        word = "b" + word[1:]
        print("Fix:", word)
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_string_assignment_type_error()
