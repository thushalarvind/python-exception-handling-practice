"""
Program: tuple assignment type error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_tuple_assignment_type_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: tuple assignment type error')
    print("Read the error, then compare the correction below.")
    try:
        point = (4, 7)
        try:
            point[0] = 9
        except TypeError as error:
            print("Error:", type(error).__name__, "-", error)
        point = [4, 7]
        point[0] = 9
        print("Fix:", point)
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_tuple_assignment_type_error()
