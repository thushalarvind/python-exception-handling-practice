# Business Purpose: Send an account confirmation email through SMTP.
# Error Explained: SMTPException means the mail service rejected or failed the send operation.
# Example Input: SMTP service rejected the message
from http import HTTPStatus

import smtplib

def send_confirmation():
    raise smtplib.SMTPException("Mail service rejected the message.")

try:
    result = send_confirmation()

except smtplib.SMTPException as error:
    print(f"Error: {type(error).__name__} - SMTPException means the mail service rejected or failed the send operation.")
    print("HTTP response:", HTTPStatus.BAD_GATEWAY.value)
    result = "Save the email for a later retry"
    print("Corrected result:", result)

else:
    print("Result:", result)
    print("Request completed successfully.")

finally:
    print("Backend operation completed.")

# Expected Output:
# Error: SMTPException - SMTPException means the mail service rejected or failed the send operation.
# HTTP response: 502
# Corrected result: Save the email for a later retry
# Backend operation completed.
