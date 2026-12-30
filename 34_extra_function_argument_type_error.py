"""
Program: Passing too many function arguments
Business purpose: Format a student's name for a certificate.
Error explained: TypeError happens when a function receives more arguments than it accepts.
Example input: student_name = "Meera"
"""

def demonstrate_extra_function_argument_type_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Passing too many function arguments")

    try:
        def certificate_name(name):
            return name.title()

        student_name = "Meera"
        result = certificate_name(student_name, "Science", 2026)
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens when a function receives more arguments than it accepts.")
        result = certificate_name(student_name)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_extra_function_argument_type_error()
