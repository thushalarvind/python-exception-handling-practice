numerator, divisor = 24, 0
try:
    print(numerator / divisor)
except ZeroDivisionError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", numerator / 4)

