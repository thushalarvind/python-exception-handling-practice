from datetime import datetime

try:
    datetime.strptime("31-02-2025", "%d-%m-%Y")
except ValueError as error:
    print("Error:", type(error).__name__, "-", error)
date_value = datetime.strptime("28-02-2025", "%d-%m-%Y")
print("Fix:", date_value.date())

