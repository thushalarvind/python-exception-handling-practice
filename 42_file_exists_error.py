"""
Program: Creating a file that already exists
Business purpose: Create a report only when it has not been created yet.
Error explained: FileExistsError happens when exclusive file creation targets an existing file.
Example input: report_path = "report.txt" (already exists)
"""

def demonstrate_file_exists_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Creating a file that already exists")

    try:
        from pathlib import Path
        from tempfile import TemporaryDirectory

        temporary_folder = TemporaryDirectory()
        report_path = Path(temporary_folder.name) / "report.txt"
        report_path.write_text("Existing report", encoding="utf-8")
        result = report_path.open("x", encoding="utf-8")
        print("Result:", result)

    except FileExistsError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: FileExistsError happens when exclusive file creation targets an existing file.")
        result = report_path.read_text(encoding="utf-8")
        temporary_folder.cleanup()
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_file_exists_error()
