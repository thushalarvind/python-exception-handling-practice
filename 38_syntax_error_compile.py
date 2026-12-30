# Business Purpose: Check a short rule before running a calculation.
# Error Explained: SyntaxError happens when Python code does not follow Python grammar.
# Example Input: source = "if score > 50 print('Pass')"

try:
    source = "if score > 50 print('Pass')"
    compile(source, "<practice>", "exec")
    result = "Corrected code is valid."
    print("Result:", result)

except SyntaxError as error:
    print(f"Error: {type(error).__name__}: {error}")
    source = "if score > 50:\n    print('Pass')"
    compile(source, "<practice>", "exec")
    result = "Corrected code is valid."
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: SyntaxError: invalid syntax (<practice>, line 1)
# Corrected result: Corrected code is valid.
# Program execution completed.
