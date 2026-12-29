try:
    print(student_nam)
except NameError as error:
    print("Error:", type(error).__name__, "-", error)
student_name = "Asha"
print("Fix:", student_name)

