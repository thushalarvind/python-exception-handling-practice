# Business Purpose: Allow only an editor to save a student report.
# Error Explained: PermissionError happens when a user or process is not allowed to perform an operation.
# Example Input: user_role = "viewer"

try:
    def save_report(role):
        if role != "editor":
            raise PermissionError("Only an editor can save this report.")
        return "Report saved"

    user_role = "viewer"
    result = save_report(user_role)
    print("Result:", result)

except PermissionError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = save_report("editor")
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: PermissionError: Only an editor can save this report.
# Corrected result: Report saved
# Program execution completed.
