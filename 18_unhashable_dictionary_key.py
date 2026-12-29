try:
    {[1, 2]: 90}
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
scores = {(1, 2): 90}
print("Fix:", scores[(1, 2)])

