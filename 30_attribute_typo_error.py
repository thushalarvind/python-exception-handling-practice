"""
Program: Calling a misspelled string method
Business purpose: Make a student's name uppercase for a report.
Error explained: AttributeError happens because the requested method name does not exist.
Example input: student_name = "Anu"
"""

def demonstrate_attribute_typo_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Calling a misspelled string method")

    try:
        student_name = "Anu"
        result = student_name.uppercase()
        print("Result:", result)

    except AttributeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: AttributeError happens because the requested method name does not exist.")
        result = student_name.upper()
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_attribute_typo_error()
