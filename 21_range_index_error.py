values = range(3)
try:
    print(values[3])
except IndexError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", values[2])

