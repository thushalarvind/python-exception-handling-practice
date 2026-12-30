# Business Purpose: Read a student's enrollment date.
# Error Explained: ValueError happens when the date text is not a real calendar date.
# Example Input: date_text = "2026-02-30"

try:
    from datetime import date
    date_text = "2026-02-30"
    result = date.fromisoformat(date_text)
    print("Result:", result)

except ValueError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = date.fromisoformat("2026-02-28")
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ValueError: day 30 must be in range 1..28 for month 2 in year 2026
# Corrected result: 2026-02-28
# Program execution completed.
