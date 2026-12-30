"""
Program: Calling a function without a required argument
Business purpose: Calculate an order total from its price and delivery fee.
Error explained: TypeError happens when a function call leaves out a required parameter.
Example input: price = 500, delivery_fee = 40
"""

def demonstrate_missing_function_argument_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Calling a function without a required argument")

    try:
        def order_total(price, delivery_fee):
            return price + delivery_fee

        price = 500
        delivery_fee = 40
        result = order_total(price)
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens when a function call leaves out a required parameter.")
        result = order_total(price, delivery_fee)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_missing_function_argument_type_error()
