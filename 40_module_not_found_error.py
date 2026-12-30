# Business Purpose: Load a module needed to format a report.
# Error Explained: ModuleNotFoundError happens when Python cannot locate the requested module.
# Example Input: module_name = "school_reports_missing"

try:
    import importlib
    module_name = "school_reports_missing"
    result = importlib.import_module(module_name)
    print("Result:", result)

except ModuleNotFoundError as error:
    print(f"Error: {type(error).__name__}: {error}")
    result = importlib.import_module("math").sqrt(81)
    print("Corrected result:", result)

else:
    print("Operation completed without an error.")

finally:
    print("Program execution completed.")

# Expected Output:
# Error: ModuleNotFoundError: No module named 'school_reports_missing'
# Corrected result: 9.0
# Program execution completed.
