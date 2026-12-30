# Business Purpose: Validate a student's mark before saving it.
# Error Explained: AssertionError happens when the condition in assert is false.
# Example Input: marks = 120

try:
    marks = 120

    def validate_marks(value):
        assert 0 <= value <= 100, "Marks must be from 0 to 100"
        return value

    result = validate_marks(marks)
    print("Result:", result)

except AssertionError as error:
    print(f"Error: {type(error).__name__}: {error}")
    marks = 92
    result = validate_marks(marks)
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: AssertionError: Marks must be from 0 to 100
# Corrected result: 92
# Program execution completed.
