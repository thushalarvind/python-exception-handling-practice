"""
Program: module not found error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_module_not_found_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: module not found error')
    print("Read the error, then compare the correction below.")
    try:
        try:
            import package_that_does_not_exist
        except ModuleNotFoundError as error:
            print("Error:", type(error).__name__, "-", error.name)
        import math
        print("Fix: sqrt(9) =", math.sqrt(9))
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_module_not_found_error()
