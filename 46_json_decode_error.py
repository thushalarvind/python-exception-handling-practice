# Business Purpose: Load a simple student record from JSON.
# Error Explained: JSONDecodeError happens when the text is not valid JSON.
# Example Input: json_text = "{name: Maya}"

try:
    import json
    json_text = "{name: Maya}"
    result = json.loads(json_text)
    print("Result:", result)

except json.JSONDecodeError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = json.loads('{"name": "Maya"}')
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
# Corrected result: {'name': 'Maya'}
# Program execution completed.
