"""
Program: list remove value error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_list_remove_value_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: list remove value error')
    print("Read the error, then compare the correction below.")
    try:
        colors = ["blue", "green"]
        try:
            colors.remove("red")
        except ValueError as error:
            print("Error:", type(error).__name__, "-", error)
        if "red" in colors:
            colors.remove("red")
        print("Fix: list =", colors)
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_list_remove_value_error()
