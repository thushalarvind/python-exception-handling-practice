"""
Program: Adding a base case to recursion
Business purpose: Count down before a report is printed.
Error explained: RecursionError happens when a function keeps calling itself without reaching a stopping condition.
Example input: start = 3
"""

def demonstrate_recursion_error_base_case() -> None:
    """Run this one small classroom example."""
    print("Practice: Adding a base case to recursion")

    try:
        def count_down(number):
            return count_down(number - 1)

        start = 3
        result = count_down(start)
        print("Result:", result)

    except RecursionError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: RecursionError happens when a function keeps calling itself without reaching a stopping condition.")
        def safe_count_down(number):
            if number <= 0:
                return "Done"
            return safe_count_down(number - 1)
        result = safe_count_down(start)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_recursion_error_base_case()
