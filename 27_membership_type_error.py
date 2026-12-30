"""
Program: Checking membership in a number
Business purpose: Check whether a course code appears in the enrollment list.
Error explained: TypeError happens because the in operator needs a collection on its right side.
Example input: course_code = "CS101", enrolled = 3
"""

def demonstrate_membership_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Checking membership in a number")

    try:
        course_code = "CS101"
        enrolled = 3
        result = course_code in enrolled
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because the in operator needs a collection on its right side.")
        enrolled = ["CS101", "DB101"]
        result = course_code in enrolled
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_membership_type_error()
