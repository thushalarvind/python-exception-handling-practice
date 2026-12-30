# Business Purpose: Ignore a webhook event that the backend already processed.
# Error Explained: A duplicate event ID should not create a second payment or order update.
# Example Input: event_id = "evt-1" was already processed
from http import HTTPStatus

processed_events = {"evt-1"}

def process_event(event_id):
    if event_id in processed_events:
        raise ValueError("Webhook event was already processed.")
    processed_events.add(event_id)
    return "Event processed"

try:
    result = process_event("evt-1")

except ValueError as error:
    print(f"Error: {type(error).__name__} - A duplicate event ID should not create a second payment or order update.")
    print("HTTP response:", HTTPStatus.OK.value)
    result = "Return success without processing the duplicate again"
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: ValueError - A duplicate event ID should not create a second payment or order update.
# HTTP response: 200
# Corrected result: Return success without processing the duplicate again
# Backend operation completed.
