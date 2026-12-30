"""
Program: Preserving the cause of a conversion error
Business purpose: Convert an age and explain the original input problem.
Error explained: Exception chaining keeps the original exception available as the cause of a clearer error.
Example input: age_text = "many"
"""

def demonstrate_exception_chaining_finally() -> None:
    """Run this one small classroom example."""
    print("Practice: Preserving the cause of a conversion error")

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
        print("Correction idea: Exception chaining keeps the original exception available as the cause of a clearer error.")
        print("Original cause:", type(error.__cause__).__name__)
        result = parse_age("18")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_exception_chaining_finally()
