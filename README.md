# Password Generator CLI

A command-line tool for generating cryptographically secure random passwords.

## Features

- Generate random passwords with configurable length
- Include or exclude special characters
- Cryptographically secure randomness using Python's `secrets` module
- Cross-platform CLI (Linux, macOS, Windows)

## Installation

### From Source (Development)

```bash
# Clone or navigate to repository
cd password-generator

# Install in development mode
pip install -e .

# Run
password-gen
```

### From PyPI (Future)

```bash
pip install password-generator
password-gen --version
```

## Usage

### Basic Usage

```bash
# Generate default 12-character password (letters + digits)
password-gen

# Generate 20-character password
password-gen --length 20

# Include special characters
password-gen --special

# Short options
password-gen -l 16 -s
```

### Advanced Options

```bash
# Exclude letters (digits + special only)
password-gen --no-letters --special

# Exclude digits (letters + special only)
password-gen --no-digits --special

# Custom length with special characters
password-gen --length 32 --special
```

### Help and Version

```bash
# Show help
password-gen --help

# Show version
password-gen --version
```

## Examples

### Scenario 1: Standard Password

```bash
$ password-gen
aBc123XyZ9wq
```

### Scenario 2: High-Security Password

```bash
$ password-gen --length 32 --special
aBc!@#123XyZ9wqJkL456MnO%P&*()_+-
```

### Scenario 3: Numeric PIN

```bash
$ password-gen --length 8 --no-letters
12345678
```

### Scenario 4: Use in Scripts

```bash
#!/bin/bash

# Generate and use password
NEW_PASS=$(password-gen --length 16 --special)
echo "Generated password: $NEW_PASS"

# Export to environment
export DB_PASSWORD=$(password-gen -l 20 --special)
```

## Development

### Prerequisites

- Python 3.11+
- pip

### Setup

```bash
# Install dependencies
pip install -e .[dev]

# Run tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html
```

### Testing

```bash
# Run all tests
pytest

# Run specific test types
pytest tests/unit/
pytest tests/contract/
pytest tests/integration/

# Run with verbose output
pytest -v
```

### Building

```bash
# Build distribution
python -m build

# Install from local build
pip install dist/password_generator-0.1.0.tar.gz
```

## Character Sets

The tool uses the following character sets:

| Type | Characters | Count |
|------|------------|-------|
| Lowercase | a-z | 26 |
| Uppercase | A-Z | 26 |
| Digits | 0-9 | 10 |
| Special | `!@#$%^&*()_+-=[]{}|;:,.<>?/~` | 30 |

**Default**: Letters + Digits (62 characters)  
**With `--special`**: All sets (92 characters)

## Security

Passwords are generated using Python's `secrets` module, which is designed for cryptographic purposes and provides better randomness than the `random` module.

## License

MIT