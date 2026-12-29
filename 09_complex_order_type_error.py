left, right = 3 + 2j, 4 + 1j
try:
    print(left < right)
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix: real-part comparison =", left.real < right.real)

