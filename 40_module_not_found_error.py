try:
    import package_that_does_not_exist
except ModuleNotFoundError as error:
    print("Error:", type(error).__name__, "-", error.name)
import math
print("Fix: sqrt(9) =", math.sqrt(9))

