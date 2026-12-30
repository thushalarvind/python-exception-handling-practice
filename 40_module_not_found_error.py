"""
Program: Importing a module that is not installed
Business purpose: Load a module needed to format a report.
Error explained: ModuleNotFoundError happens when Python cannot locate the requested module.
Example input: module_name = "school_reports_missing"
"""

def demonstrate_module_not_found_error() -> None:
    """Run this one small classroom example."""
    print("Practice: Importing a module that is not installed")

    try:
        import importlib
        module_name = "school_reports_missing"
        result = importlib.import_module(module_name)
        print("Result:", result)

    except ModuleNotFoundError as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: ModuleNotFoundError happens when Python cannot locate the requested module.")
        result = importlib.import_module("math").sqrt(81)
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_module_not_found_error()
