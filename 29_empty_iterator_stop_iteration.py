try:
    next(iter([]))
except StopIteration:
    print("Error: iterator has no next item.")
print("Fix:", next(iter([]), "nothing here"))

