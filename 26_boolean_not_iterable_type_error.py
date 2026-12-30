"""
Program: Looping over a boolean value
Business purpose: Display permission flags for a user.
Error explained: TypeError happens because True or False is one value, not a collection.
Example input: permissions = True
"""

def demonstrate_boolean_not_iterable_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Looping over a boolean value")

    try:
        permissions = True
        result = list(permissions)
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because True or False is one value, not a collection.")
        permissions = [True]
        result = list(permissions)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_boolean_not_iterable_type_error()
