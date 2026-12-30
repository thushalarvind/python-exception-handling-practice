"""
Program: Unpacking the wrong number of values
Business purpose: Assign a student's name, age, and course from a record.
Error explained: ValueError happens when the number of variables does not match the tuple values.
Example input: record = ("Nila", 20, "Biology")
"""

def demonstrate_tuple_unpack_value_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Unpacking the wrong number of values")

    try:
        record = ("Nila", 20, "Biology")
        result = student_name, age = record
        print("Result:", result)

    except ValueError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ValueError happens when the number of variables does not match the tuple values.")
        student_name, age, course = record
        result = f"{student_name}, {age}, {course}"
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_tuple_unpack_value_error()
