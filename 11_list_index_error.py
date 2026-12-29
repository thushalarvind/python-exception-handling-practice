names = ["Asha", "Ravi"]
try:
    print(names[2])
except IndexError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", names[1])

