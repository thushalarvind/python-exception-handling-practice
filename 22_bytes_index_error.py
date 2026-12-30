"""
Program: Reading beyond a bytes value
Business purpose: Read a character code from a short message.
Error explained: IndexError happens when the requested byte position is outside the bytes value.
Example input: message = b"CAT", position = 3
"""

def demonstrate_bytes_index_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Reading beyond a bytes value")

    try:
        message = b"CAT"
        position = 3
        result = message[position]
        print("Result:", result)

    except IndexError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: IndexError happens when the requested byte position is outside the bytes value.")
        result = message[2]
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_bytes_index_error()
