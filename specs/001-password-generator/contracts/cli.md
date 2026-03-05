# CLI Contract: Password Generator

**Phase**: 1 (Design & Contracts)  
**Date**: 2026-03-05  
**Scope**: Command-line interface contract for password generator

---

## Command Invocation

### Executable Name
- **Unix/macOS/Linux**: `password-gen` 
- **Windows**: `password-gen.exe` or `password-gen` (via py launcher or wrapper)

### Installation
After development, available as:
- `python -m password_generator` (package invocation)
- `password-gen` (installed console script via setuptools)

---

## CLI Specification

### Syntax

```
password-gen [OPTIONS]
```

### Options (Flags)

| Flag | Short | Type | Default | Description |
|------|-------|------|---------|-------------|
| `--length` | `-l` | INTEGER | 12 | Password length (1-10000 characters) |
| `--special` | `-s` | FLAG | False | Include special characters (!@#$%^&*...) |
| `--no-letters` | N/A | FLAG | False | Exclude letters (lowercase + uppercase) |
| `--no-digits` | N/A | FLAG | False | Exclude digits (0-9) |
| `--help` | `-h` | FLAG | N/A | Display help message and exit |
| `--version` | `-v` | FLAG | N/A | Display version and exit |

### Behavior

#### Successful Execution
**Precondition**: All arguments valid

**Output**:
- **stdout**: A single line containing the generated password (no leading/trailing whitespace except newline)
- **Example**: 
  ```
  aBc123XyZ9wq
  ```

**Exit Code**: 0

**Invariants**:
- Exactly one password per invocation
- Password length matches `--length` argument (or 12 if not specified)
- Character composition matches requested flags:
  - Contains only letters if no `--special` given
  - Contains letters and digits by default
  - Adds special characters if `--special` flag provided
  - Excludes categories if `--no-letters` or `--no-digits` used

---

#### Help Request
**Trigger**: `password-gen --help` or `password-gen -h`

**Output (stdout)**:
```
usage: password-gen [-h] [-v] [-l LENGTH] [-s] [--no-letters] [--no-digits]

Generate a random password.

options:
  -h, --help            Show this help message and exit.
  -v, --version         Show version and exit.
  -l, --length LENGTH   Password length in characters (default: 12, max: 10000).
  -s, --special         Include special characters in password.
  --no-letters          Exclude letters from password.
  --no-digits           Exclude digits from password.

Examples:
  password-gen                           # 12-char password with letters and digits
  password-gen --length 20               # 20-char password
  password-gen -l 16 --special           # 16-char password with special chars
  password-gen --no-digits               # Password with letters and special chars only
```

**Exit Code**: 0

---

#### Version Request
**Trigger**: `password-gen --version` or `password-gen -v`

**Output (stdout)**:
```
password-generator 0.1.0
```

**Exit Code**: 0

---

#### Validation Error
**Precondition**: Invalid argument(s)

**Scenarios**:

**a. Non-numeric length**
- **Invocation**: `password-gen --length abc`
- **stderr**: 
  ```
  Error: --length must be a positive integer.
  ```
- **Exit Code**: 2

**b. Length out of range (< 1)**
- **Invocation**: `password-gen --length 0`
- **stderr**: 
  ```
  Error: Length must be at least 1 character.
  ```
- **Exit Code**: 2

**c. Length out of range (> 10000)**
- **Invocation**: `password-gen --length 10001`
- **stderr**: 
  ```
  Error: Length must not exceed 10000 characters.
  ```
- **Exit Code**: 2

**d. No character sets selected**
- **Invocation**: `password-gen --no-letters --no-digits`
- **stderr**: 
  ```
  Error: At least one character set must be enabled (letters, digits, or special).
  ```
- **Exit Code**: 2

**e. Unknown option/flag**
- **Invocation**: `password-gen --unknown-flag`
- **stderr**: 
  ```
  usage: password-gen [-h] [-v] [-l LENGTH] [-s] [--no-letters] [--no-digits]
  password-gen: error: unrecognized arguments: --unknown-flag
  ```
- **Exit Code**: 2

---

#### Runtime Error (Rare)
**Scenario**: Cryptographic randomness unavailable (OS-level failure)

- **stderr**:
  ```
  Error: Failed to generate password. Please try again.
  ```
- **Exit Code**: 1

---

## Character Sets

### Default Character Pool

When no exclusion flags used, includes:
- **Letters**: `a-z` + `A-Z` (52 total)
- **Digits**: `0-9` (10 total)
- **Special** (if `--special`): `!@#$%^&*()_+-=[]{}|;:,.<>?/~` (30 total)

### Character Inclusion Rules

| Flag Combination | Letters | Digits | Special | Total Charset Size |
|------------------|---------|--------|---------|---|
| (default) | ✓ | ✓ | ✗ | 62 |
| `--special` | ✓ | ✓ | ✓ | 92 |
| `--no-letters` | ✗ | ✓ | ✗ | 10 |
| `--no-digits` | ✓ | ✗ | ✗ | 52 |
| `--no-letters --no-digits` | ✗ | ✗ | ERROR | (invalid) |
| `--no-letters --special` | ✗ | ✓ | ✓ | 40 |
| `--no-digits --special` | ✓ | ✗ | ✓ | 82 |

---

## Contract Testing Requirements

This contract definition enables the following test structure:

### Unit Tests (Library)
- Test `generate(request)` with various PasswordRequest inputs
- Verify password properties: length, character composition, randomness

### Contract Tests (CLI)
- **Happy Path**: `password-gen` → 12-char password, exit 0
- **With Length**: `password-gen -l 20` → 20-char password, exit 0
- **With Special**: `password-gen --special` → password includes special chars, exit 0
- **Error Handling**: Invalid flags → descriptive stderr error, exit code 2
- **Help**: `--help` flag → displays usage, exit 0
- **Version**: `--version` flag → displays version, exit 0

### Integration Tests (Library → CLI)
- Verify library output appears correctly in CLI stdout
- Verify formatting and newlines
- Verify multiple invocations produce different passwords (randomness)

---

## Notes on Implementation

- Error messages to stderr; success output to stdout (standard Unix convention)
- Exit codes follow convention: 0 (success), 2 (user error), 1 (runtime error)
- No interactive prompts; all input via CLI arguments
- No configuration files; all options via flags
- Minimal output: Just the password + newline on success
- Character set can be customized in future versions via additional flags
