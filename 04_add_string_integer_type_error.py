"""
Program: Adding a text number and an integer
Business purpose: Add a new order quantity to the current stock.
Error explained: TypeError happens because Python cannot add a string and an integer as numbers.
Example input: stock_text = "10", new_items = 5
"""

def demonstrate_add_string_integer_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Adding a text number and an integer")

    try:
        stock_text = "10"
        new_items = 5
        result = stock_text + new_items
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because Python cannot add a string and an integer as numbers.")
        result = int(stock_text) + new_items
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_add_string_integer_type_error()
