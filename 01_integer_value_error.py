"""
Program: Converting text to an integer
Business purpose: Read an employee age from text and convert it to a whole number.
Error explained: ValueError happens when int() receives text that is not a whole number.
Example input: age_text = "twenty"
"""

def demonstrate_integer_value_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Converting text to an integer")

    try:
        age_text = "twenty"
        result = int(age_text)
        print("Result:", result)

    except ValueError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ValueError happens when int() receives text that is not a whole number.")
        result = int("20")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_integer_value_error()
