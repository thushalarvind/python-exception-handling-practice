items = ["pen", "book"]
try:
    print(items[1.0])
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", items[1])

