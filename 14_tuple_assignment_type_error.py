point = (4, 7)
try:
    point[0] = 9
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
point = [4, 7]
point[0] = 9
print("Fix:", point)

