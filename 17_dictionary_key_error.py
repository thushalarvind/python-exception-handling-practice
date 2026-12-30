"""
Program: Looking up a missing dictionary key
Business purpose: Find a student's department in a student record.
Error explained: KeyError happens when a dictionary is indexed with a key that is not present.
Example input: student = {"name": "Leela", "age": 19}
"""

def demonstrate_dictionary_key_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Looking up a missing dictionary key")

    try:
        student = {"name": "Leela", "age": 19}
        result = student["department"]
        print("Result:", result)

    except KeyError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: KeyError happens when a dictionary is indexed with a key that is not present.")
        result = student.get("department", "Not assigned")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_dictionary_key_error()
