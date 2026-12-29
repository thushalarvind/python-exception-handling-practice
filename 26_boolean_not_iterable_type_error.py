try:
    for item in True:
        print(item)
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
for item in [True]:
    print("Fix: list item =", item)

