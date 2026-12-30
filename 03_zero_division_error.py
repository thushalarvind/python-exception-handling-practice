"""
Program: Dividing a total by a quantity
Business purpose: Find the average cost per item.
Error explained: ZeroDivisionError happens when a number is divided by zero.
Example input: total_cost = 120, item_count = 0
"""

def demonstrate_zero_division_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Dividing a total by a quantity")

    try:
        total_cost = 120
        item_count = 0
        result = total_cost / item_count
        print("Result:", result)

    except ZeroDivisionError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ZeroDivisionError happens when a number is divided by zero.")
        item_count = 4
        result = total_cost / item_count
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_zero_division_error()
