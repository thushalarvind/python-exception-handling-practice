"""
Program: unhashable set item
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_unhashable_set_item() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: unhashable set item')
    print("Read the error, then compare the correction below.")
    try:
        try:
            {[1, 2], 3}
        except TypeError as error:
            print("Error:", type(error).__name__, "-", error)
        print("Fix:", {(1, 2), 3})
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_unhashable_set_item()
