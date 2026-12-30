"""
Program: Converting invalid date text
Business purpose: Read a student's enrollment date.
Error explained: ValueError happens when the date text is not a real calendar date.
Example input: date_text = "2026-02-30"
"""

def demonstrate_invalid_date_value_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Converting invalid date text")

    try:
        from datetime import date
        date_text = "2026-02-30"
        result = date.fromisoformat(date_text)
        print("Result:", result)

    except ValueError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ValueError happens when the date text is not a real calendar date.")
        result = date.fromisoformat("2026-02-28")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_invalid_date_value_error()
