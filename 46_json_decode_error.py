"""
Program: Reading invalid JSON text
Business purpose: Load a simple student record from JSON.
Error explained: JSONDecodeError happens when the text is not valid JSON.
Example input: json_text = "{name: Maya}"
"""

def demonstrate_json_decode_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Reading invalid JSON text")

    try:
        import json
        json_text = "{name: Maya}"
        result = json.loads(json_text)
        print("Result:", result)

    except json.JSONDecodeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: JSONDecodeError happens when the text is not valid JSON.")
        result = json.loads('{"name": "Maya"}')
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_json_decode_error()
