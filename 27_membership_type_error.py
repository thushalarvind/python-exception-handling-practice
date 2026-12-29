try:
    print("a" in 3)
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", "a" in "cat")

