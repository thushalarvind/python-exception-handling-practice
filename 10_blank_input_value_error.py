text = "   "
try:
    if not text.strip():
        raise ValueError("Input cannot be blank.")
    int(text)
except ValueError as error:
    print("Error:", type(error).__name__, "-", error)
print("Fix:", int("18"))

