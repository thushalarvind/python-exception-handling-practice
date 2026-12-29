import math
try:
    math.exp(1000)
except OverflowError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix: exp(5) =", round(math.exp(5), 2))

