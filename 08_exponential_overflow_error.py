"""
Program: Calculating a very large exponential
Business purpose: Calculate growth for a small business forecast.
Error explained: OverflowError happens when an exponential result is too large to represent.
Example input: growth_rate = 1000
"""

def demonstrate_exponential_overflow_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Calculating a very large exponential")

    try:
        import math
        growth_rate = 1000
        result = math.exp(growth_rate)
        print("Result:", result)

    except OverflowError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: OverflowError happens when an exponential result is too large to represent.")
        result = math.exp(5)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_exponential_overflow_error()
