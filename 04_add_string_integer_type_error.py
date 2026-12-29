try:
    print("10" + 12)
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", int("10") + 12)

