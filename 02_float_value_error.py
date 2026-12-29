try:
    float("twenty")
except ValueError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", float("20.50"))

