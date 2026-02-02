import re
from typing import Optional

from email_validator import EmailNotValidError, validate_email

CRLF_RE = re.compile(r"[\r\n]+")
CONTROL_RE = re.compile(r"[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]")


def normalize_address(email: str) -> Optional[str]:
    """
    Validate and normalize an email address.

    Args:
        email (str): Email address to be validated.

    Returns:
        validated.normalized (str) | None : Normalized email address if
            validation passes, otherwise None.
    """
    if not email:
        return None
    email = CRLF_RE.sub("", email).strip()
    try:
        validated = validate_email(email)
        return validated.normalized
    except EmailNotValidError:
        return None


def sanitize_subject(subject: str, max_len=255) -> str:
    """
    Normalize an email subject text.

    Args:
        subject (str): Subject text to be normalized.
        max_len (int): Maximum allowed subject length.

    Returns:
        subject (str): Normalized email subject text.
    """
    subject = CRLF_RE.sub(" ", subject)
    subject = CONTROL_RE.sub("", subject)
    subject = re.sub(r"\s+", " ", subject).strip()
    return subject[:max_len]


def sanitize_body(body: str, max_len=10000) -> str:
    """
    Normalize an email body text.

    Args:
        body (str): Body text to be normalized.
        max_len (int): Maximum allowed subject length.

    Returns:
        body (str): Normalized email body text.
    """
    body = (body or "").replace("\r\n", "\n").replace("\r", "\n")
    body = CONTROL_RE.sub("", body)
    body = re.sub(r"\n{4,}", "\n\n\n", body).strip()
    return body[:max_len]
