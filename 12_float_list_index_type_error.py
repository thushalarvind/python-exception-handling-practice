"""
Program: Using a decimal list position
Business purpose: Read a mark from a list of marks.
Error explained: TypeError happens because list indexes must be integers or slices.
Example input: marks = [80, 90, 95], position = 1.5
"""

def demonstrate_float_list_index_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Using a decimal list position")

    try:
        marks = [80, 90, 95]
        position = 1.5
        result = marks[position]
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because list indexes must be integers or slices.")
        result = marks[1]
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_float_list_index_type_error()
