try:
    int("102", 2)
except ValueError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix: binary 101 =", int("101", 2))

