"""
Program: Writing text into a memory view
Business purpose: Update one byte in an editable data buffer.
Error explained: TypeError happens because a memory view over bytes expects an integer byte value.
Example input: buffer = bytearray(b"CAT"), new_letter = "D"
"""

def demonstrate_memoryview_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Writing text into a memory view")

    try:
        buffer = bytearray(b"CAT")
        view = memoryview(buffer)
        new_letter = "D"
        result = view[0] = new_letter
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because a memory view over bytes expects an integer byte value.")
        view[0] = ord(new_letter)
        result = buffer.decode()
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_memoryview_type_error()
