"""
Program: memoryview type error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_memoryview_type_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: memoryview type error')
    print("Read the error, then compare the correction below.")
    try:
        view = memoryview(bytearray(1))
        try:
            view[0] = "A"
        except TypeError as error:
            print("Error:", type(error).__name__, "-", error)
        view[0] = 65
        print("Fix: byte =", view[0])
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_memoryview_type_error()
