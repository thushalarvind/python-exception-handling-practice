try:
    bytes([300])
except ValueError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", bytes([255]))

