def repeat_forever():
    return repeat_forever()

try:
    repeat_forever()
except RecursionError:
    print("Error: recursion reached Python's call limit.")

def countdown(number):
    if number == 0:
        return "done"
    return countdown(number - 1)

print("Fix:", countdown(3))

