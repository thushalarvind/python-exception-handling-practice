"""
Program: Opening a missing report file
Business purpose: Read a report and create a replacement when the file is missing.
Error explained: FileNotFoundError happens when a requested path does not point to a file.
Example input: path = "missing_report.txt"
"""

def demonstrate_file_not_found_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Opening a missing report file")

    try:
        from pathlib import Path
        from tempfile import TemporaryDirectory

        temporary_folder = TemporaryDirectory()
        report_path = Path(temporary_folder.name) / "missing_report.txt"
        result = report_path.read_text(encoding="utf-8")
        print("Result:", result)

    except FileNotFoundError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: FileNotFoundError happens when a requested path does not point to a file.")
        report_path.write_text("Practice report", encoding="utf-8")
        result = report_path.read_text(encoding="utf-8")
        temporary_folder.cleanup()
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_file_not_found_error()
