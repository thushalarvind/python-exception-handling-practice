"""
Program: Converting binary text
Business purpose: Convert a binary code into its decimal value.
Error explained: ValueError happens when the text contains a digit that is not valid in base 2.
Example input: binary_text = "102"
"""

def demonstrate_invalid_binary_value_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Converting binary text")

    try:
        binary_text = "102"
        result = int(binary_text, 2)
        print("Result:", result)

    except ValueError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ValueError happens when the text contains a digit that is not valid in base 2.")
        result = int("1010", 2)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_invalid_binary_value_error()
