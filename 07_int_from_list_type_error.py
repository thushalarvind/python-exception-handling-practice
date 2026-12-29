values = ["10"]
try:
    int(values)
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", int(values[0]))

