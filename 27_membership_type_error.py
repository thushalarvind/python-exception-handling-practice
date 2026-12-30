# Business Purpose: Check whether a course code appears in the enrollment list.
# Error Explained: TypeError happens because the in operator needs a collection on its right side.
# Example Input: course_code = "CS101", enrolled = 3

try:
    course_code = "CS101"
    enrolled = 3
    result = course_code in enrolled
    print("Result:", result)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    enrolled = ["CS101", "DB101"]
    result = course_code in enrolled
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: argument of type 'int' is not a container or iterable
# Corrected result: True
# Program execution completed.
