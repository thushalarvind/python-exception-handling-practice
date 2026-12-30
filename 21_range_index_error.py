# Business Purpose: Read a day number from a five-day work week.
# Error Explained: IndexError happens when the requested range position does not exist.
# Example Input: work_days = range(5), position = 5

try:
    work_days = range(5)
    position = 5
    result = work_days[position]
    print("Result:", result)

except IndexError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = work_days[4]
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: IndexError: range object index out of range
# Corrected result: 4
# Program execution completed.
