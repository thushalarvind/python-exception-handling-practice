"""
Program: bytes index error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_bytes_index_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: bytes index error')
    print("Read the error, then compare the correction below.")
    try:
        data = b"OK"
        try:
            print(data[2])
        except IndexError as error:
            print("Error:", type(error).__name__, "-", error)
        print("Fix: second byte =", data[1])
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_bytes_index_error()
