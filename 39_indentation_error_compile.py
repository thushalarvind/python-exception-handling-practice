"""
Program: Finding an indentation error
Business purpose: Check that a small function is indented correctly.
Error explained: IndentationError happens when a code block is not indented where Python expects it.
Example input: source = "def greet():\nprint('Hello')"
"""

def demonstrate_indentation_error_compile() -> None:
    """Run this one small classroom example."""
    print("Practice: Finding an indentation error")

    try:
        source = "def greet():\nprint('Hello')"
        result = compile(source, "<practice>", "exec")
        print("Result:", result)

    except IndentationError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: IndentationError happens when a code block is not indented where Python expects it.")
        source = "def greet():\n    print('Hello')"
        result = compile(source, "<practice>", "exec")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_indentation_error_compile()
