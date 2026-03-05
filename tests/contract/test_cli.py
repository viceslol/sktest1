import pytest


def test_default_invocation(run_cli):
    """Test default invocation: password-gen with no args returns 12-char password."""
    result = run_cli([])

    # Should exit successfully
    assert result.returncode == 0

    # Should have output to stdout
    assert result.stdout.strip()
    password = result.stdout.strip()

    # Should be exactly 12 characters
    assert len(password) == 12

    # Should contain only letters and digits (no special chars by default)
    assert password.isalnum()

    # Should contain at least one letter and one digit (basic randomness check)
    assert any(c.isalpha() for c in password)
    assert any(c.isdigit() for c in password)

    # No stderr output
    assert not result.stderr.strip()


def test_length_option(run_cli):
    """Test --length option: password-gen --length 20 returns 20-char password."""
    result = run_cli(["--length", "20"])

    # Should exit successfully
    assert result.returncode == 0

    # Should have output to stdout
    assert result.stdout.strip()
    password = result.stdout.strip()

    # Should be exactly 20 characters
    assert len(password) == 20

    # Should contain only letters and digits (no special chars by default)
    assert password.isalnum()

    # Should contain at least one letter and one digit
    assert any(c.isalpha() for c in password)
    assert any(c.isdigit() for c in password)

    # No stderr output
    assert not result.stderr.strip()


def test_special_option(run_cli):
    """Test --special option: password-gen -l 16 --special returns 16-char password with special chars."""
    result = run_cli(["-l", "16", "--special"])

    # Should exit successfully
    assert result.returncode == 0

    # Should have output to stdout
    assert result.stdout.strip()
    password = result.stdout.strip()

    # Should be exactly 16 characters
    assert len(password) == 16

    # Should contain special characters (not just alnum)
    assert not password.isalnum()

    # Should contain at least one letter, one digit, and one special char
    assert any(c.isalpha() for c in password)
    assert any(c.isdigit() for c in password)
    # Check for special chars by ensuring not all are alnum
    assert any(not c.isalnum() for c in password)

    # No stderr output
    assert not result.stderr.strip()


def test_valid_characters_only(run_cli):
    """Test password contains only valid characters from selected charset (no whitespace or control chars)."""
    # Test default charset (letters + digits)
    result1 = run_cli([])
    password1 = result1.stdout.strip()
    for char in password1:
        assert char.isalnum(), f"Invalid character '{char}' in password"

    # Test with special chars
    result2 = run_cli(["--special"])
    password2 = result2.stdout.strip()
    valid_chars = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:,.<>?/~")
    for char in password2:
        assert char in valid_chars, f"Invalid character '{char}' in password"


def test_invalid_length_non_numeric(run_cli):
    """Test invalid length (non-numeric): password-gen --length abc returns error to stderr with exit code 2."""
    result = run_cli(["--length", "abc"])

    # Should exit with code 2 (usage error)
    assert result.returncode == 2

    # Should have error message in stderr
    assert "Error:" in result.stderr
    assert "positive integer" in result.stderr.lower() or "invalid" in result.stderr.lower()

    # No stdout output
    assert not result.stdout.strip()


def test_invalid_length_zero(run_cli):
    """Test invalid length (zero): password-gen --length 0 returns error to stderr with exit code 2."""
    result = run_cli(["--length", "0"])

    # Should exit with code 2 (usage error)
    assert result.returncode == 2

    # Should have specific error message
    assert "Error:" in result.stderr
    assert "at least 1" in result.stderr.lower() or "between 1 and 10000" in result.stderr.lower()

    # No stdout output
    assert not result.stdout.strip()


def test_invalid_length_too_large(run_cli):
    """Test invalid length (too large): password-gen --length 10001 returns error to stderr with exit code 2."""
    result = run_cli(["--length", "10001"])

    # Should exit with code 2 (usage error)
    assert result.returncode == 2

    # Should have specific error message
    assert "Error:" in result.stderr
    assert "not exceed 10000" in result.stderr.lower() or "between 1 and 10000" in result.stderr.lower()

    # No stdout output
    assert not result.stdout.strip()


def test_no_charset_selected(run_cli):
    """Test no charset selected: password-gen --no-letters --no-digits returns error to stderr with exit code 2."""
    result = run_cli(["--no-letters", "--no-digits"])

    # Should exit with code 2 (usage error)
    assert result.returncode == 2

    # Should have specific error message
    assert "Error:" in result.stderr
    assert "character set" in result.stderr.lower() or "charset" in result.stderr.lower()

    # No stdout output
    assert not result.stdout.strip()


def test_unknown_flag(run_cli):
    """Test unknown flag: password-gen --unknown-flag returns usage error to stderr with exit code 2."""
    result = run_cli(["--unknown-flag"])

    # Should exit with code 2 (usage error)
    assert result.returncode == 2

    # Should have usage error in stderr
    assert "usage:" in result.stderr.lower() or "unrecognized arguments" in result.stderr.lower()

    # No stdout output
    assert not result.stdout.strip()


def test_help_flag(run_cli):
    """Test help flag: password-gen --help prints usage to stdout and exits with code 0."""
    result = run_cli(["--help"])

    # Should exit successfully
    assert result.returncode == 0

    # Should have usage information in stdout
    assert "usage:" in result.stdout.lower()
    assert "password-gen" in result.stdout
    assert "--length" in result.stdout
    assert "--special" in result.stdout

    # No stderr output
    assert not result.stderr.strip()


def test_help_short_flag(run_cli):
    """Test short help flag: password-gen -h prints usage to stdout and exits with code 0."""
    result = run_cli(["-h"])

    # Should exit successfully
    assert result.returncode == 0

    # Should have usage information in stdout
    assert "usage:" in result.stdout.lower()

    # No stderr output
    assert not result.stderr.strip()


def test_version_flag(run_cli):
    """Test version flag: password-gen --version prints version to stdout and exits with code 0."""
    result = run_cli(["--version"])

    # Should exit successfully
    assert result.returncode == 0

    # Should have version information in stdout
    assert "password-generator 0.1.0" in result.stdout

    # No stderr output
    assert not result.stderr.strip()


def test_version_short_flag(run_cli):
    """Test short version flag: password-gen -v prints version to stdout and exits with code 0."""
    result = run_cli(["-v"])

    # Should exit successfully
    assert result.returncode == 0

    # Should have version information in stdout
    assert "password-generator 0.1.0" in result.stdout

    # No stderr output
    assert not result.stderr.strip()