try:
    for item in None:
        print(item)
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
for item in []:
    print(item)
print("Fix: handle None as an empty result.")

