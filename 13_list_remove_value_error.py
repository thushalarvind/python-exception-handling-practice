colors = ["blue", "green"]
try:
    colors.remove("red")
except ValueError as error:
    print("Error:", type(error).__name__, "-", error)
if "red" in colors:
    colors.remove("red")
print("Fix: list =", colors)

