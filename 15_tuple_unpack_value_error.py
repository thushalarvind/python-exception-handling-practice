# Business Purpose: Assign a student's name, age, and course from a record.
# Error Explained: ValueError happens when the number of variables does not match the tuple values.
# Example Input: record = ("Nila", 20, "Biology")

record = ("Nila", 20, "Biology")

try:
    result = student_name, age = record

except ValueError as error:
    print(f"Error: {type(error).__name__}: {error}")
    student_name, age, course = record
    result = f"{student_name}, {age}, {course}"
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ValueError: too many values to unpack (expected 2, got 3)
# Corrected result: Nila, 20, Biology
# Program execution completed.
