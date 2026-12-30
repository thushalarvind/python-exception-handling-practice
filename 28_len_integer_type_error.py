"""
Program: Finding the length of an integer
Business purpose: Count the digits in an employee ID.
Error explained: TypeError happens because len() expects a sized collection, not an integer.
Example input: employee_id = 12345
"""

def demonstrate_len_integer_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Finding the length of an integer")

    try:
        employee_id = 12345
        result = len(employee_id)
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because len() expects a sized collection, not an integer.")
        result = len(str(employee_id))
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_len_integer_type_error()
