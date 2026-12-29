"""
Program: recursion error base case
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_recursion_error_base_case() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: recursion error base case')
    print("Read the error, then compare the correction below.")
    try:
        def repeat_forever():
            return repeat_forever()

        try:
            repeat_forever()
        except RecursionError:
            print("Error: recursion reached Python's call limit.")

        def countdown(number):
            if number == 0:
                return "done"
            return countdown(number - 1)

        print("Fix:", countdown(3))
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_recursion_error_base_case()
