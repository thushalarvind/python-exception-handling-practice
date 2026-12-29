numbers = {10, 20, 30}
try:
    print(numbers[0])
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix: smallest =", sorted(numbers)[0])

