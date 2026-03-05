from dataclasses import dataclass
from typing import Set
import secrets

from . import config


@dataclass(frozen=True)
class Password:
    value: str
    length: int
    charset_categories: Set[str]


@dataclass
class PasswordRequest:
    length: int = 12
    include_letters: bool = True
    include_digits: bool = True
    include_special: bool = False


def validate_request(request: PasswordRequest) -> None:
    """Validate a password request. Raise ValueError if invalid."""
    if request.length < 1 or request.length > 10000:
        raise ValueError("Length must be between 1 and 10000 characters")
    
    if not (request.include_letters or request.include_digits or request.include_special):
        raise ValueError("At least one character set must be enabled (letters, digits, or special)")


def generate(request: PasswordRequest) -> Password:
    """Generate a password based on the request."""
    validate_request(request)
    
    # Build charset from selected categories
    charset = ""
    categories = set()
    
    if request.include_letters:
        charset += config.LOWERCASE_LETTERS + config.UPPERCASE_LETTERS
        categories.add("letters")
    
    if request.include_digits:
        charset += config.DIGITS
        categories.add("digits")
    
    if request.include_special:
        charset += config.SPECIAL_CHARS
        categories.add("special")
    
    # Generate password by sampling from charset
    password_chars = [secrets.choice(charset) for _ in range(request.length)]
    password_value = "".join(password_chars)
    
    return Password(
        value=password_value,
        length=request.length,
        charset_categories=categories
    )