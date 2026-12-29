try:
    {[1, 2], 3}
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", {(1, 2), 3})

