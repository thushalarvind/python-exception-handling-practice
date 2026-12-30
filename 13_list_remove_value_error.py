"""
Program: Removing a name that is not in a list
Business purpose: Remove a student from the attendance list.
Error explained: ValueError happens when list.remove() cannot find the requested value.
Example input: attendees = ["Ravi", "Mina"], absent_name = "Kavi"
"""

def demonstrate_list_remove_value_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Removing a name that is not in a list")

    try:
        attendees = ["Ravi", "Mina"]
        absent_name = "Kavi"
        result = attendees.remove(absent_name)
        print("Result:", result)

    except ValueError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ValueError happens when list.remove() cannot find the requested value.")
        attendees.remove("Mina")
        result = attendees
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_list_remove_value_error()
