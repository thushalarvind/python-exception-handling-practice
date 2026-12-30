# Business Purpose: Read student names from bytes that contain UTF-8 text.
# Error Explained: UnicodeDecodeError happens when bytes cannot be decoded with the selected encoding.
# Example Input: name_bytes = b'\xff'

try:
    name_bytes = b'\xff'
    result = name_bytes.decode("utf-8")
    print("Result:", result)

except UnicodeDecodeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = "Maya".encode("utf-8").decode("utf-8")
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
# Corrected result: Maya
# Program execution completed.
