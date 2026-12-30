"""
Program: Handling a blank age entry
Business purpose: Convert a form field into an employee age.
Error explained: ValueError happens because an empty string does not contain an integer.
Example input: age_text = ""
"""

def demonstrate_blank_input_value_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Handling a blank age entry")

    try:
        age_text = ""
        result = int(age_text)
        print("Result:", result)

    except ValueError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ValueError happens because an empty string does not contain an integer.")
        result = int("18")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_blank_input_value_error()
