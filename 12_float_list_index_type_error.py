# Business Purpose: Read a mark from a list of marks.
# Error Explained: TypeError happens because list indexes must be integers or slices.
# Example Input: marks = [80, 90, 95], position = 1.5

try:
    marks = [80, 90, 95]
    position = 1.5
    result = marks[position]
    print("Result:", result)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = marks[1]
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: list indices must be integers or slices, not float
# Corrected result: 90
# Program execution completed.
