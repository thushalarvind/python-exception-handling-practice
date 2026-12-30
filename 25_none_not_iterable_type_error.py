"""
Program: Looping over a missing course list
Business purpose: Display the courses selected by a student.
Error explained: TypeError happens because None is not an iterable value.
Example input: courses = None
"""

def demonstrate_none_not_iterable_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Looping over a missing course list")

    try:
        courses = None
        result = list(courses)
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because None is not an iterable value.")
        courses = ["Python", "SQL"]
        result = list(courses)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_none_not_iterable_type_error()
