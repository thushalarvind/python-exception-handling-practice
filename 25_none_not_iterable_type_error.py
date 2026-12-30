# Business Purpose: Display the courses selected by a student.
# Error Explained: TypeError happens because None is not an iterable value.
# Example Input: courses = None

try:
    courses = None
    result = list(courses)
    print("Result:", result)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    courses = ["Python", "SQL"]
    result = list(courses)
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: 'NoneType' object is not iterable
# Corrected result: ['Python', 'SQL']
# Program execution completed.
