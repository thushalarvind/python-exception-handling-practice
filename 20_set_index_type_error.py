"""
Program: Trying to read a set by index
Business purpose: Choose the first department alphabetically.
Error explained: TypeError happens because sets do not support numeric indexes.
Example input: departments = {"Sales", "Accounts", "Support"}
"""

def demonstrate_set_index_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Trying to read a set by index")

    try:
        departments = {"Sales", "Accounts", "Support"}
        result = departments[0]
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because sets do not support numeric indexes.")
        result = sorted(departments)[0]
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_set_index_type_error()
