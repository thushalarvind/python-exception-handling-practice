"""
Program: Reading a missing list position
Business purpose: Read a student's name from a class list.
Error explained: IndexError happens when a list position is outside the available range.
Example input: students = ["Asha", "Bala", "Chen"]; wanted_index = 4
"""

def demonstrate_list_index_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Reading a missing list position")

    try:
        students = ["Asha", "Bala", "Chen"]
        wanted_index = 4
        result = students[wanted_index]
        print("Result:", result)

    except IndexError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: IndexError happens when a list position is outside the available range.")
        result = students[2]
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_list_index_error()
