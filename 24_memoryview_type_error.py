view = memoryview(bytearray(1))
try:
    view[0] = "A"
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
view[0] = 65
print("Fix: byte =", view[0])

