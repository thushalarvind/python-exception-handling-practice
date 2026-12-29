import re

try:
    re.compile("[")
except re.error as error:
    print("Error:", type(error).__name__, "-", error.msg)
pattern = re.compile(r"[A-Z]+")
print("Fix: matches ABC =", bool(pattern.fullmatch("ABC")))

