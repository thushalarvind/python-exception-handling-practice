"""
Program: float list index type error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_float_list_index_type_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: float list index type error')
    print("Read the error, then compare the correction below.")
    try:
        items = ["pen", "book"]
        try:
            print(items[1.0])
        except TypeError as error:
            print("Error:", type(error).__name__, "-", error)
        print("Fix:", items[1])
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_float_list_index_type_error()
