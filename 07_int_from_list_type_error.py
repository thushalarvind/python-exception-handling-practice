"""
Program: Converting a list directly to an integer
Business purpose: Read a student ID from a one-item list.
Error explained: TypeError happens because int() does not convert a list directly.
Example input: student_ids = ["204"]
"""

def demonstrate_int_from_list_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Converting a list directly to an integer")

    try:
        student_ids = ["204"]
        result = int(student_ids)
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because int() does not convert a list directly.")
        result = int(student_ids[0])
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_int_from_list_type_error()
