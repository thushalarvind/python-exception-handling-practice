"""
Program: indentation error compile
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_indentation_error_compile() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: indentation error compile')
    print("Read the error, then compare the correction below.")
    try:
        bad_source = "def greet():\nprint('hello')"
        try:
            compile(bad_source, "practice.py", "exec")
        except IndentationError as error:
            print("Error:", type(error).__name__, "-", error.msg)
        compile("def greet():\n    print('hello')", "practice.py", "exec")
        print("Fix: function body is indented.")
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_indentation_error_compile()
