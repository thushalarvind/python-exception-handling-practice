bad_source = "if True print('hello')"
try:
    compile(bad_source, "practice.py", "exec")
except SyntaxError as error:
    print("Error:", type(error).__name__, "-", error.msg)
compile("if True: print('hello')", "practice.py", "exec")
print("Fix: syntax is valid.")

