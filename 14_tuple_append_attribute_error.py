"""
Program: Trying to add an employee to a tuple
Business purpose: Store employee names in an immutable tuple and try to add one more name.
Error explained: AttributeError happens because tuples do not provide an append() method.
Example input: employees = ("Rahul", "Priya", "Amit"), new_employee = "Sneha"
"""

def demonstrate_tuple_append_attribute_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Trying to add an employee to a tuple")

    try:
        employees = ("Rahul", "Priya", "Amit")
        new_employee = "Sneha"
        result = employees.append(new_employee)
        print("Result:", result)

    except AttributeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: AttributeError happens because tuples do not provide an append() method.")
        employees = employees + (new_employee,)
        result = employees
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_tuple_append_attribute_error()
