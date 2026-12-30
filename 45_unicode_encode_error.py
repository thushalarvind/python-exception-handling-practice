# Business Purpose: Prepare a student's name for a text export.
# Error Explained: UnicodeEncodeError happens when the chosen encoding cannot represent a character.
# Example Input: student_name = chr(233)

try:
    student_name = chr(233)
    result = student_name.encode("ascii")
    print("Result:", result)

except UnicodeEncodeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = student_name.encode("utf-8")
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: UnicodeEncodeError: 'ascii' codec can't encode character '\xe9' in position 0: ordinal not in range(128)
# Corrected result: b'\xc3\xa9'
# Program execution completed.
