"""
Program: Using a misspelled variable name
Business purpose: Print the total marks recorded for a student.
Error explained: NameError happens when Python cannot find the requested variable.
Example input: total_marks = 96
"""

def demonstrate_name_typo_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Using a misspelled variable name")

    try:
        total_marks = 96
        result = total_makrs
        print("Result:", result)

    except NameError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: NameError happens when Python cannot find the requested variable.")
        result = total_marks
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_name_typo_error()
