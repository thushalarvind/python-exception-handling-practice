# Business Purpose: Read a character code from a short message.
# Error Explained: IndexError happens when the requested byte position is outside the bytes value.
# Example Input: message = b"CAT", position = 3

try:
    message = b"CAT"
    position = 3
    result = message[position]
    print("Result:", result)

except IndexError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = message[2]
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: IndexError: index out of range
# Corrected result: 84
# Program execution completed.
