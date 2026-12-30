"""
Program: Finding a syntax error in a code string
Business purpose: Check a short rule before running a calculation.
Error explained: SyntaxError happens when Python code does not follow Python grammar.
Example input: source = "if score > 50 print('Pass')"
"""

def demonstrate_syntax_error_compile() -> None:
    """Run this one small classroom example."""
    print("Practice: Finding a syntax error in a code string")

    try:
        source = "if score > 50 print('Pass')"
        result = compile(source, "<practice>", "exec")
        print("Result:", result)

    except SyntaxError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: SyntaxError happens when Python code does not follow Python grammar.")
        source = "if score > 50:\n    print('Pass')"
        result = compile(source, "<practice>", "exec")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_syntax_error_compile()
