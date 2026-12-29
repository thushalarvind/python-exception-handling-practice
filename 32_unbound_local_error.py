"""UnboundLocalError: read a local variable before its assignment."""
message = "outside"

def show_message():
    try:
        print(message)
        message = "inside"
    except UnboundLocalError as error:
        print("Error:", type(error).__name__, "- local message is read before assignment.")
        message = "inside"
        print("Fix:", message)

show_message()
