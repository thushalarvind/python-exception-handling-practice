"""
Program: Reading from an empty iterator
Business purpose: Get the next ticket number from a queue.
Error explained: StopIteration happens when next() is called after an iterator has no values.
Example input: ticket_queue = []
"""

def demonstrate_empty_iterator_stop_iteration() -> None:
    """Run this one small classroom example."""
    print("Practice: Reading from an empty iterator")

    try:
        ticket_queue = []
        result = next(iter(ticket_queue))
        print("Result:", result)

    except StopIteration as error:
        print(f"Error: {type(error).__name__}: {error}")
        print("Correction idea: StopIteration happens when next() is called after an iterator has no values.")
        result = next(iter(ticket_queue), "No tickets")
        print("Corrected result:", result)

    else:
        print("Operation completed without an error.")

    finally:
        print("Program execution completed.")


if __name__ == "__main__":
    demonstrate_empty_iterator_stop_iteration()
