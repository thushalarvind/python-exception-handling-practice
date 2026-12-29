def greet(name):
    return f"Hello, {name}"

try:
    greet("Asha", "Ravi")
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", greet("Asha"))

