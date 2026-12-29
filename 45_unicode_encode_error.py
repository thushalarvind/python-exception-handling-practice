text = "வணக்கம்"
try:
    text.encode("ascii")
except UnicodeEncodeError as error:
    print("Error:", type(error).__name__, "-", error.encoding)
print("Fix:", text.encode("utf-8").decode("utf-8"))

