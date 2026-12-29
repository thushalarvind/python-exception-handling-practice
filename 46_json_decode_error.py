import json

try:
    json.loads("{name: Asha}")
except json.JSONDecodeError as error:
    print("Error:", type(error).__name__, "-", error.msg)
student = json.loads('{"name": "Asha"}')
print("Fix:", student)

