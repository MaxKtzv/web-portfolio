import smtplib
import ssl
from email.message import EmailMessage

from services.sanitizer import (
    normalize_address,
    sanitize_body,
    sanitize_subject,
)


# On actual website implemented correctly
def send_email(data: dict) -> None:
    """
    Send an email via SMTP after verifying HTML form data.

    Args:
        data (dict): HTML form data containing email address, subject, and message.

    Returns:
        None.
    """
    email = EmailMessage()
    email["reply-to"] = normalize_address(data.get("email"))
    email["to"] = "reciever@mail.com"
    email["subject"] = sanitize_subject(data.get("subject"))

    context = ssl.create_default_context()
    email.set_content(sanitize_body(data.get("message")))

    with smtplib.SMTP(host="smtp.gmail.com", port=587) as smtp:
        smtp.ehlo()
        smtp.starttls(context=context)
        smtp.ehlo()
        smtp.login("email@gmail.com", "email_password")
        smtp.send_message(email)
