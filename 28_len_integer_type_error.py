try:
    len(7)
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix: digit count =", len(str(7)))

