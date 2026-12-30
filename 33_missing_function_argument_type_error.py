# Business Purpose: Calculate an order total from its price and delivery fee.
# Error Explained: TypeError happens when a function call leaves out a required parameter.
# Example Input: price = 500, delivery_fee = 40

def order_total(price, delivery_fee):
    return price + delivery_fee

price = 500
delivery_fee = 40

try:
    result = order_total(price)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = order_total(price, delivery_fee)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: order_total() missing 1 required positional argument: 'delivery_fee'
# Corrected result: 540
# Program execution completed.
