try:
    print(10 - "3")
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", 10 - int("3"))

