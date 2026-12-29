marks = -1
try:
    assert marks >= 0, "Marks cannot be negative."
except AssertionError as error:
    print("Error:", type(error).__name__, "-", error)
if marks < 0:
    print("Fix: reject negative marks before saving.")

