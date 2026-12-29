data = b"OK"
try:
    print(data[2])
except IndexError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix: second byte =", data[1])

