"""
Program: Checking that a mark is in range
Business purpose: Validate a student's mark before saving it.
Error explained: AssertionError happens when the condition in assert is false.
Example input: marks = 120
"""

def demonstrate_assertion_error_marks() -> None:
    """Run this one small classroom example."""
    print("Practice: Checking that a mark is in range")

    try:
        marks = 120

        def validate_marks(value):
            assert 0 <= value <= 100, "Marks must be from 0 to 100"
            return value

        result = validate_marks(marks)
        print("Result:", result)

    except AssertionError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: AssertionError happens when the condition in assert is false.")
        marks = 92
        result = validate_marks(marks)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_assertion_error_marks()
