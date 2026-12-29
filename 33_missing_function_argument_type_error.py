def add(first_number, second_number):
    return first_number + second_number

try:
    add(10)
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", add(10, 20))

