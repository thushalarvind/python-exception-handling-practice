# Business Purpose: Create a report only when it has not been created yet.
# Error Explained: FileExistsError happens when exclusive file creation targets an existing file.
# Example Input: report_path = "report.txt" (already exists)

from pathlib import Path
from tempfile import TemporaryDirectory

temporary_folder = TemporaryDirectory()
report_path = Path(temporary_folder.name) / "report.txt"
report_path.write_text("Existing report", encoding="utf-8")

try:
    with report_path.open("x", encoding="utf-8"):
        result = "Report created"

except FileExistsError as error:
    print("Error: FileExistsError: the report file already exists.")
    result = report_path.read_text(encoding="utf-8")
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Operation completed without an error.")

finally:
    temporary_folder.cleanup()
    print("Program execution completed.")

# Expected Output:
# Error: FileExistsError: the report file already exists.
# Corrected result: Existing report
# Program execution completed.
