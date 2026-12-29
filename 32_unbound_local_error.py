"""
Program: unbound local error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_unbound_local_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: unbound local error')
    print("Read the error, then compare the correction below.")
    try:
        message = "outside"

        def show_local_message():
            try:
                print(message)
                message = "inside"
            except UnboundLocalError as error:
                print("Error:", type(error).__name__, "- local message is read before assignment.")
                message = "inside"
                print("Correction:", message)

        show_local_message()
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_unbound_local_error()
