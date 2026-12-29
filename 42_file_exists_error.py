"""
Program: file exists error
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_file_exists_error() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: file exists error')
    print("Read the error, then compare the correction below.")
    try:
        from pathlib import Path
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as folder:
            file_path = Path(folder) / "notes.txt"
            file_path.touch()
            try:
                file_path.mkdir()
            except FileExistsError:
                print("Error: a file already uses that path.")
            folder_path = Path(folder) / "notes-folder"
            folder_path.mkdir(exist_ok=True)
            print("Fix: directory ready =", folder_path.is_dir())
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_file_exists_error()
