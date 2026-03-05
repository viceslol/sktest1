import pytest

from password_generator.lib import PasswordRequest, generate


def test_generate_returns_password_object():
    """Test generate() returns a Password object."""
    request = PasswordRequest()
    result = generate(request)

    # Should return Password instance
    from password_generator.lib import Password
    assert isinstance(result, Password)


def test_generate_correct_length():
    """Test generate() returns password with matching length."""
    request = PasswordRequest(length=25)
    password = generate(request)

    assert password.length == 25
    assert len(password.value) == 25


def test_generate_default_charset():
    """Test generate() with default request uses letters and digits."""
    request = PasswordRequest()
    password = generate(request)

    # Should include letters and digits categories
    assert 'letters' in password.charset_categories
    assert 'digits' in password.charset_categories
    assert 'special' not in password.charset_categories

    # Password should be alnum
    assert password.value.isalnum()


def test_generate_with_special():
    """Test generate() with special=True includes special category."""
    request = PasswordRequest(include_special=True)
    password = generate(request)

    assert 'special' in password.charset_categories
    # Should contain non-alnum characters
    assert not password.value.isalnum()


def test_generate_valid_characters_only():
    """Test generated password contains only characters from requested charset."""
    from password_generator.config import LOWERCASE_LETTERS, UPPERCASE_LETTERS, DIGITS, SPECIAL_CHARS

    # Test default (letters + digits)
    request1 = PasswordRequest()
    password1 = generate(request1)
    valid_chars1 = LOWERCASE_LETTERS + UPPERCASE_LETTERS + DIGITS
    for char in password1.value:
        assert char in valid_chars1

    # Test with special
    request2 = PasswordRequest(include_special=True)
    password2 = generate(request2)
    valid_chars2 = valid_chars1 + SPECIAL_CHARS
    for char in password2.value:
        assert char in valid_chars2


def test_password_request_defaults():
    """Test default PasswordRequest creates 12-length request with letters=True, digits=True, special=False."""
    request = PasswordRequest()

    assert request.length == 12
    assert request.include_letters is True
    assert request.include_digits is True
    assert request.include_special is False


def test_validate_request_empty_charset():
    """Test validate_request raises ValueError for empty charset selection."""
    from password_generator.lib import validate_request

    # Request with no charsets selected
    request = PasswordRequest(include_letters=False, include_digits=False, include_special=False)

    with pytest.raises(ValueError, match="No character sets selected"):
        validate_request(request)