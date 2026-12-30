"""
Program: Encoding a name with ASCII
Business purpose: Prepare a student's name for a text export.
Error explained: UnicodeEncodeError happens when the chosen encoding cannot represent a character.
Example input: student_name = chr(233)
"""

def demonstrate_unicode_encode_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Encoding a name with ASCII")

    try:
        student_name = chr(233)
        result = student_name.encode("ascii")
        print("Result:", result)

    except UnicodeEncodeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: UnicodeEncodeError happens when the chosen encoding cannot represent a character.")
        result = student_name.encode("utf-8")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_unicode_encode_error()
