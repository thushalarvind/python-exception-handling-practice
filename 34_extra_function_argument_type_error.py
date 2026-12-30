# Business Purpose: Format a student's name for a certificate.
# Error Explained: TypeError happens when a function receives more arguments than it accepts.
# Example Input: student_name = "Meera"

try:
    def certificate_name(name):
        return name.title()

    student_name = "Meera"
    result = certificate_name(student_name, "Science", 2026)
    print("Result:", result)

except TypeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = certificate_name(student_name)
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: TypeError: certificate_name() takes 1 positional argument but 3 were given
# Corrected result: Meera
# Program execution completed.
