# Business Purpose: Look up a subject score by its subject name.
# Error Explained: TypeError happens because lists are mutable and cannot be dictionary keys.
# Example Input: scores = {"Math": 90}

try:
    scores = {"Math": 90}
    result = scores[["Math"]]
    print("Result:", result)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = scores["Math"]
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
# Corrected result: 90
# Program execution completed.
