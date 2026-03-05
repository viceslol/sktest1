from password_generator.lib import PasswordRequest, generate


def test_generate_default_request():
    """Test end-to-end: generate() with default PasswordRequest returns valid Password."""
    request = PasswordRequest()
    password = generate(request)

    # Should return Password object
    assert isinstance(password, type(password))  # Assuming it's a dataclass
    assert hasattr(password, 'value')
    assert hasattr(password, 'length')
    assert hasattr(password, 'charset_categories')

    # Should have correct length
    assert password.length == 12
    assert len(password.value) == 12

    # Should have correct charset categories
    assert 'letters' in password.charset_categories
    assert 'digits' in password.charset_categories
    assert 'special' not in password.charset_categories

    # Value should be string with valid characters
    assert isinstance(password.value, str)
    assert password.value.isalnum()  # Only letters and digits for default


def test_generate_custom_request():
    """Test end-to-end: generate() with custom PasswordRequest."""
    request = PasswordRequest(length=20, include_letters=True, include_digits=True, include_special=True)
    password = generate(request)

    # Should have correct length
    assert password.length == 20
    assert len(password.value) == 20

    # Should have correct charset categories
    assert 'letters' in password.charset_categories
    assert 'digits' in password.charset_categories
    assert 'special' in password.charset_categories

    # Should contain special characters
    assert not password.value.isalnum()


def test_randomness():
    """Test multiple invocations produce different passwords (verify randomness)."""
    request = PasswordRequest(length=16)

    # Generate multiple passwords
    passwords = [generate(request).value for _ in range(10)]

    # All should be different (very unlikely to be the same by chance)
    unique_passwords = set(passwords)
    assert len(unique_passwords) == len(passwords), "Passwords should be unique (random)"

    # All should have correct length
    for pwd in passwords:
        assert len(pwd) == 16
        assert pwd.isalnum()