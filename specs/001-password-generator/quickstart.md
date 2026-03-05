# Quickstart: Password Generator CLI

**Get started generating passwords in seconds.**

---

## Installation

### From Source (Development)

```bash
# Clone or navigate to repository
cd password-generator

# Install in development mode
pip install -e .

# Verify installation
password-gen --version
```

### From PyPI (Future)

```bash
pip install password-generator
password-gen --version
```

---

## Basic Usage

### Generate a Default Password

```bash
$ password-gen
aBc123XyZ9wq
```

✅ **Result**: 12-character password with letters and digits.

---

### Specify Password Length

```bash
$ password-gen --length 20
aBc123XyZ9wqJkL456MnO

$ password-gen -l 16
aBc123XyZ9wqJkL4
```

✅ **Result**: Password of your chosen length.

---

### Add Special Characters

```bash
$ password-gen --special
aBc!@#123XyZ9wq

$ password-gen -l 20 --special
aBc!@#123XyZ9wqJkL4@$%
```

✅ **Result**: Password includes special characters like `!@#$%^&*`, etc.

---

### Exclude Character Types

Exclude letters:
```bash
$ password-gen --no-letters
12345678!@#$
```

Exclude digits:
```bash
$ password-gen --no-digits
aBcXyZqwerty
```

Exclude letters and digits, keep only special (requires `--special`):
```bash
$ password-gen --no-letters --no-digits --special
!@#$%^&*()_+
```

---

## Common Scenarios

### Scenario 1: Password for High-Security Account

Need a long, complex password with special characters?

```bash
$ password-gen --length 32 --special
aB3c!@#$XyZ9wqJkL456MnO%P&*()_+-
```

💡 **Tip**: 32 characters with special chars provides excellent security.

---

### Scenario 2: PIN or Simple Numeric Code

Need only digits?

```bash
$ password-gen --length 8 --no-letters
12345678
```

💡 **Tip**: Use `--no-letters` to generate numeric-only passwords.

---

### Scenario 3: Memorable Alphanumeric Password

Standard letters and digits, no special characters:

```bash
$ password-gen --length 12
aBc123XyZ9wq
```

💡 **Tip**: Default behavior (no flags needed) gives letters + digits.

---

### Scenario 4: Use Password in Script

```bash
#!/bin/bash

# Generate and store password
NEW_PASS=$(password-gen --length 16 --special)

# Use it
echo "New password: $NEW_PASS"

# Or export to environment
export DB_PASSWORD=$(password-gen -l 20 --special)
```

✅ **stdout-based design** makes it easy to pipe into other tools.

---

## Help & Version

### Display Help

```bash
$ password-gen --help
# or
$ password-gen -h
```

Shows all available options and examples.

---

### Check Version

```bash
$ password-gen --version
# or
$ password-gen -v
```

Displays current version (e.g., `password-generator 0.1.0`).

---

## Error Handling

### Invalid Length

```bash
$ password-gen --length abc
Error: --length must be a positive integer.
```

Exit code: 2

### Length Out of Range

```bash
$ password-gen --length 10001
Error: Length must not exceed 10000 characters.
```

Exit code: 2

### No Character Sets Selected

```bash
$ password-gen --no-letters --no-digits
Error: At least one character set must be enabled (letters, digits, or special).
```

Exit code: 2

---

## Tips & Tricks

### Regenerate Until You Like One

```bash
# Keep running until you get a password you like
password-gen --length 16 --special
```

Each run produces a new random password.

---

### Use with Password Managers

```bash
# Generate and copy to clipboard (macOS)
password-gen | pbcopy

# Generate and copy to clipboard (Linux)
password-gen | xclip -selection clipboard

# Generate and copy to clipboard (Windows PowerShell)
password-gen | Set-Clipboard
```

---

### Batch Generate Multiple Passwords

```bash
#!/bin/bash

# Generate 5 passwords
for i in {1..5}; do
  echo "Password $i: $(password-gen --length 16)"
done
```

---

## What's Next?

- 📖 Read the [CLI Contract](contracts/cli.md) for full specification
- 🏗️ Check the [Data Model](data-model.md) for implementation details
- 🧪 Run tests with `pytest` (when you clone the repo)
- 🐛 Report bugs or request features on GitHub

---

## Character Sets (Reference)

### Standard Characters Used

| Type | Characters | Count |
|------|------------|-------|
| Lowercase | a-z | 26 |
| Uppercase | A-Z | 26 |
| Digits | 0-9 | 10 |
| Special | !@#$%^&*()_+-=[]{}&#124;;:,.<>?/~ | 30 |

**Default (no flags)**: Lowercase + Uppercase + Digits = 62 characters  
**With `--special`**: All four sets = 92 characters

---

## Performance

Password generation is **instant** — typically completes in <1ms. You can safely call it repeatedly without performance concerns.

```bash
$ time password-gen
real    0m0.012s
user    0m0.008s
sys     0m0.004s
```

Even generating 1000-character passwords completes in under 1 second on any modern machine.
