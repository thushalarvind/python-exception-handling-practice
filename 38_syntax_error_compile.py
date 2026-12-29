"""
Program: syntax error compile
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_syntax_error_compile() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: syntax error compile')
    print("Read the error, then compare the correction below.")
    try:
        bad_source = "if True print('hello')"
        try:
            compile(bad_source, "practice.py", "exec")
        except SyntaxError as error:
            print("Error:", type(error).__name__, "-", error.msg)
        compile("if True: print('hello')", "practice.py", "exec")
        print("Fix: syntax is valid.")
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_syntax_error_compile()
