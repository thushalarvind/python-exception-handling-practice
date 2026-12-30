"""
Program: Using a list as a dictionary key
Business purpose: Look up a subject score by its subject name.
Error explained: TypeError happens because lists are mutable and cannot be dictionary keys.
Example input: scores = {"Math": 90}
"""

def demonstrate_unhashable_dictionary_key() -> None:
    """Run this one small classroom example."""
    print("Practice: Using a list as a dictionary key")

    try:
        scores = {"Math": 90}
        result = scores[["Math"]]
        print("Result:", result)

    except TypeError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: TypeError happens because lists are mutable and cannot be dictionary keys.")
        result = scores["Math"]
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_unhashable_dictionary_key()
