word = "cat"
try:
    word[0] = "b"
except TypeError as error:
    print("Error:", type(error).__name__, "-", error)
word = "b" + word[1:]
print("Fix:", word)

