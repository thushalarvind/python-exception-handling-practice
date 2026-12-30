# Business Purpose: Choose the first department alphabetically.
# Error Explained: TypeError happens because sets do not support numeric indexes.
# Example Input: departments = {"Sales", "Accounts", "Support"}

departments = {"Sales", "Accounts", "Support"}

try:
    result = departments[0]

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = sorted(departments)[0]
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: 'set' object is not subscriptable
# Corrected result: Accounts
# Program execution completed.
