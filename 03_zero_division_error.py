# Business Purpose: Find the average cost per item.
# Error Explained: ZeroDivisionError happens when a number is divided by zero.
# Example Input: total_cost = 120, item_count = 0

try:
    total_cost = 120
    item_count = 0
    result = total_cost / item_count
    print("Result:", result)

except ZeroDivisionError as error:
    print(f"Error: {type(error).__name__}: {error}")
    item_count = 4
    result = total_cost / item_count
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ZeroDivisionError: division by zero
# Corrected result: 30.0
# Program execution completed.
