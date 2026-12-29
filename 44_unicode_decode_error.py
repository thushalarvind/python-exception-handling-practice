invalid_bytes = bytes([255])
try:
    invalid_bytes.decode("utf-8")
except UnicodeDecodeError as error:
    print("Error:", type(error).__name__, "-", error.reason)
print("Fix:", invalid_bytes.decode("utf-8", errors="replace"))

