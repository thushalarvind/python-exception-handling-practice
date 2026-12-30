# Business Purpose: Convert an age and explain the original input problem.
# Error Explained: Exception chaining keeps the original exception available as the cause of a clearer error.
# Example Input: age_text = "many"

try:
    def parse_age(age_text):
        try:
            return int(age_text)
        except ValueError as original_error:
            raise ValueError("Age must contain digits.") from original_error

    age_text = "many"
    result = parse_age(age_text)
    print("Result:", result)

except ValueError as error:
    print(f"Error: {type(error).__name__}: {error}")
    print("Original cause:", type(error.__cause__).__name__)
    result = parse_age("18")
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ValueError: Age must contain digits.
# Original cause: ValueError
# Corrected result: 18
# Program execution completed.
