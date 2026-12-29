"""
Program: file not found error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_file_not_found_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: file not found error')
    print("Read the error, then compare the correction below.")
    try:
        from pathlib import Path
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as folder:
            path = Path(folder) / "missing.txt"
            try:
                path.read_text(encoding="utf-8")
            except FileNotFoundError:
                print("Error: requested file was not found.")
                path.write_text("practice file", encoding="utf-8")
            print("Fix:", path.read_text(encoding="utf-8"))
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_file_not_found_error()
