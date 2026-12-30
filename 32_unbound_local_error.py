# Business Purpose: Choose the next employee status from the current status.
# Error Explained: UnboundLocalError happens when a function reads a local variable before assigning it.
# Example Input: current_status = "pending"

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

# Expected Output:
# Error: UnboundLocalError: cannot access local variable 'current_status' where it is not associated with a value
# Corrected result: approved
# Program execution completed.
