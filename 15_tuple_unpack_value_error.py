try:
    first, second = (10, 20, 30)
except ValueError as error:
    print("Error:", type(error).__name__, "-", error)
first, second, third = (10, 20, 30)
print("Fix:", first, second, third)

