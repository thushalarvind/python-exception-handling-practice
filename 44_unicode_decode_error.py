"""
Program: Decoding bytes with the wrong encoding
Business purpose: Read student names from bytes that contain UTF-8 text.
Error explained: UnicodeDecodeError happens when bytes cannot be decoded with the selected encoding.
Example input: name_bytes = b'\xff'
"""

def demonstrate_unicode_decode_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Decoding bytes with the wrong encoding")

    try:
        name_bytes = b'\xff'
        result = name_bytes.decode("utf-8")
        print("Result:", result)

    except UnicodeDecodeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: UnicodeDecodeError happens when bytes cannot be decoded with the selected encoding.")
        result = "Maya".encode("utf-8").decode("utf-8")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_unicode_decode_error()
