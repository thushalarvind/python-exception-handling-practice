"""
Program: Checking permission before saving
Business purpose: Allow only an editor to save a student report.
Error explained: PermissionError happens when a user or process is not allowed to perform an operation.
Example input: user_role = "viewer"
"""

def demonstrate_permission_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Checking permission before saving")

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
        print("Correction idea: PermissionError happens when a user or process is not allowed to perform an operation.")
        result = save_report("editor")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_permission_error()
