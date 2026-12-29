names = []
try:
    names.apend("Ravi")
except AttributeError as error:
    print("Error:", type(error).__name__, "-", error)
names.append("Ravi")
print("Fix:", names)

