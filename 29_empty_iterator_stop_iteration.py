"""
Program: empty iterator stop iteration
Learning objective: observe the exception and understand its correction.
Each file is an independent practice example.
"""

# Run this file directly to see its example input and output.
# The inner handler catches the specific error being studied.
# The outer handler is a final safety net for this classroom demo.

def demonstrate_empty_iterator_stop_iteration() -> None:
    """Demonstrate the named exception and its correction."""
    print("=" * 68)
    print('Practice example: empty iterator stop iteration')
    print("Read the error, then compare the correction below.")
    try:
        try:
            next(iter([]))
        except StopIteration:
            print("Error: iterator has no next item.")
        print("Fix:", next(iter([]), "nothing here"))
    except Exception as error:
        print(f"Unexpected error: {type(error).__name__}: {error}")
    else:
        print("The example completed without an unhandled exception.")
    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_empty_iterator_stop_iteration()
