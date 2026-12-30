"""
Program: Compiling an invalid search pattern
Business purpose: Build a pattern to find a student ID.
Error explained: re.error happens when a regular expression pattern is malformed.
Example input: pattern_text = "["
"""

def demonstrate_invalid_regex_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Compiling an invalid search pattern")

    try:
        import re
        pattern_text = "["
        result = re.compile(pattern_text)
        print("Result:", result)

    except re.error as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: re.error happens when a regular expression pattern is malformed.")
        result = re.compile(r"[A-Z]{2}[0-9]{3}")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_invalid_regex_error()
