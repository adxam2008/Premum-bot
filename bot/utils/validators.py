from __future__ import annotations

import re
from typing import Optional

import phonenumbers


def validate_phone_number(phone: str) -> tuple[bool, Optional[str]]:
    try:
        parsed = phonenumbers.parse(phone, "UZ")
        if phonenumbers.is_valid_number(parsed):
            formatted = phonenumbers.format_number(
                parsed, phonenumbers.PhoneNumberFormat.E164
            )
            return True, formatted
    except phonenumbers.NumberParseException:
        pass
    return False, None


def validate_username(username: str) -> bool:
    if not username:
        return False
    pattern = r"^[a-zA-Z0-9_]{5,32}$"
    return bool(re.match(pattern, username.lstrip("@")))


def sanitize_text(text: str, max_length: int = 500) -> str:
    dangerous_chars = ["<", ">", "&", '"', "'"]
    for char in dangerous_chars:
        text = text.replace(char, "")
    return text[:max_length].strip()
