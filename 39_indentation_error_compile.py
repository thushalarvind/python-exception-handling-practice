bad_source = "def greet():\nprint('hello')"
try:
    compile(bad_source, "practice.py", "exec")
except IndentationError as error:
    print("Error:", type(error).__name__, "-", error.msg)
compile("def greet():\n    print('hello')", "practice.py", "exec")
print("Fix: function body is indented.")

