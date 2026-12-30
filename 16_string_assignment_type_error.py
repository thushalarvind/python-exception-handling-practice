"""
Program: Changing one character in a string
Business purpose: Correct the first letter in a product code.
Error explained: TypeError happens because strings are immutable and cannot be changed by index.
Example input: product_code = "x123"
"""

def demonstrate_string_assignment_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Changing one character in a string")

    try:
        product_code = "x123"
        result = product_code[0] = "P"
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because strings are immutable and cannot be changed by index.")
        code_parts = list(product_code)
        code_parts[0] = "P"
        result = "".join(code_parts)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_string_assignment_type_error()
