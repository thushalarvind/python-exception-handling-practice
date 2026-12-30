"""
Program: Reading a local value before assigning it
Business purpose: Choose the next employee status from the current status.
Error explained: UnboundLocalError happens when a function reads a local variable before assigning it.
Example input: current_status = "pending"
"""

def demonstrate_unbound_local_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Reading a local value before assigning it")

    try:
        current_status = "pending"

        def next_status():
            if current_status == "pending":
                current_status = "approved"
            return current_status
        result = next_status()
        print("Result:", result)

    except UnboundLocalError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: UnboundLocalError happens when a function reads a local variable before assigning it.")
        def corrected_next_status(status):
            if status == "pending":
                return "approved"
            return status
        result = corrected_next_status(current_status)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_unbound_local_error()
