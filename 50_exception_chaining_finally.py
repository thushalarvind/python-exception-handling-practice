def parse_age(age_text):
    try:
        return int(age_text)
    except ValueError as original_error:
        raise ValueError("Age must use digits.") from original_error

try:
    parse_age("many")
except ValueError as error:
    print("Handled:", error)
    print("Original cause:", type(error.__cause__).__name__)
finally:
    print("Conversion attempt finished.")

