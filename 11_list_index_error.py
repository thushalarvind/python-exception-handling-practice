# Business Purpose: Read a student's name from a class list.
# Error Explained: IndexError happens when a list position is outside the available range.
# Example Input: students = ["Asha", "Bala", "Chen"]; wanted_index = 4

try:
    students = ["Asha", "Bala", "Chen"]
    wanted_index = 4
    result = students[wanted_index]
    print("Result:", result)

except IndexError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = students[2]
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: IndexError: list index out of range
# Corrected result: Chen
# Program execution completed.
