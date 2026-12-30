# Business Purpose: Check that a small function is indented correctly.
# Error Explained: IndentationError happens when a code block is not indented where Python expects it.
# Example Input: source = "def greet():\nprint('Hello')"

try:
    source = "def greet():\nprint('Hello')"
    compile(source, "<practice>", "exec")
    result = "Corrected code is valid."
    print("Result:", result)

except IndentationError as error:
    print(f"Error: {type(error).__name__}: {error}")
    source = "def greet():\n    print('Hello')"
    compile(source, "<practice>", "exec")
    result = "Corrected code is valid."
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: IndentationError: expected an indented block after function definition on line 1 (<practice>, line 2)
# Corrected result: Corrected code is valid.
# Program execution completed.
