try:
    raise PermissionError("Practice-only: access denied.")
except PermissionError as error:
    print("Error:", type(error).__name__, "-", error)
    print("Fix: request permission or choose an allowed path.")

