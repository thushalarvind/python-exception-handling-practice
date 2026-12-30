"""
Program: Reading beyond a range
Business purpose: Read a day number from a five-day work week.
Error explained: IndexError happens when the requested range position does not exist.
Example input: work_days = range(5), position = 5
"""

def demonstrate_range_index_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Reading beyond a range")

    try:
        work_days = range(5)
        position = 5
        result = work_days[position]
        print("Result:", result)

    except IndexError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: IndexError happens when the requested range position does not exist.")
        result = work_days[4]
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_range_index_error()
