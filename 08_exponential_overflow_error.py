# Business Purpose: Calculate growth for a small business forecast.
# Error Explained: OverflowError happens when an exponential result is too large to represent.
# Example Input: growth_rate = 1000

import math
growth_rate = 1000

try:
    result = math.exp(growth_rate)

except OverflowError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = math.exp(5)
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: OverflowError: math range error
# Corrected result: 148.4131591025766
# Program execution completed.
