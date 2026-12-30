"""
Program: Adding a list to a set
Business purpose: Keep a set of unique course codes.
Error explained: TypeError happens because a list is mutable and cannot be stored in a set.
Example input: course_codes = {"CS101"}, new_code = ["CS102"]
"""

def demonstrate_unhashable_set_item() -> None:
    """Run this one small classroom example."""
    print("Practice: Adding a list to a set")

    try:
        course_codes = {"CS101"}
        new_code = ["CS102"]
        result = course_codes.add(new_code)
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because a list is mutable and cannot be stored in a set.")
        course_codes.add("CS102")
        result = sorted(course_codes)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_unhashable_set_item()
