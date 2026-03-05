import pytest

from password_generator.lib import PasswordRequest, validate_request


def test_validate_request_length_too_small():
    """Test validate_request raises ValueError for length < 1."""
    request = PasswordRequest(length=0)
    
    with pytest.raises(ValueError, match="between 1 and 10000"):
        validate_request(request)


def test_validate_request_length_too_large():
    """Test validate_request raises ValueError for length > 10000."""
    request = PasswordRequest(length=10001)
    
    with pytest.raises(ValueError, match="between 1 and 10000"):
        validate_request(request)


def test_validate_request_no_charset():
    """Test validate_request raises ValueError when no charsets selected."""
    request = PasswordRequest(include_letters=False, include_digits=False, include_special=False)
    
    with pytest.raises(ValueError, match="character set"):
        validate_request(request)


def test_validate_request_valid():
    """Test validate_request passes for valid requests."""
    # Default request
    request1 = PasswordRequest()
    validate_request(request1)  # Should not raise
    
    # Custom valid request
    request2 = PasswordRequest(length=20, include_special=True)
    validate_request(request2)  # Should not raise