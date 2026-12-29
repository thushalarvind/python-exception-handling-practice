student = {"name": "Meena"}
try:
    print(student["age"])
except KeyError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", student.get("age", "not recorded"))

