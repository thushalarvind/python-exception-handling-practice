try:
    int("eighteen")
except ValueError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", int("18"))

