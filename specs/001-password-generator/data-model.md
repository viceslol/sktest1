# Data Model: Password Generator CLI

**Phase**: 1 (Design & Contracts)  
**Date**: 2026-03-05  
**Feature**: Password Generator CLI

---

## Overview

Password generation is stateless. No persistent data structures. Runtime configuration is command-line driven.

---

## Domain Entities

### 1. Password (Value Object)

**Purpose**: Represents a generated sequence of characters meeting specified criteria.

**Attributes**:
- `value: str` - The actual password string (never empty)
- `length: int` - Number of characters (1 to 10,000)
- `charset_categories: Set[str]` - Which character sets were used: {"letters", "digits", "special"}

**Validation**:
- `length >= 1` (enforced by CLI argument validation)
- `length <= 10,000` (practical upper bound)
- `value` contains only characters from requested `charset_categories`
- `len(value) == length`

**Invariants**:
- Password is immutable once created
- Never contains whitespace or control characters
- Entropy: Each character position is chosen uniformly at random from available charset

---

### 2. PasswordRequest (Input DTO)

**Purpose**: Encapsulates user preferences from CLI arguments.

**Attributes**:
- `length: int` - Desired password length (default: 12)
- `include_letters: bool` - Include lowercase + uppercase letters (default: True)
- `include_digits: bool` - Include digits 0-9 (default: True)
- `include_special: bool` - Include special characters (default: False if not --special flag; True if --special)

**Validation**:
- `length >= 1` and `length <= 10,000`
- At least one character category must be `True` (reject `--no-letters --no-digits --no-special`)
- Invalid flags cause early rejection with user-friendly error

**Parsing**:
- Parsed from CLI arguments by `cli` module
- Converted to PasswordRequest before passing to library

---

### 3. CharacterSets (Constants)

**Purpose**: Define immutable character pools for password generation.

**Content**:
```
LOWERCASE_LETTERS = "abcdefghijklmnopqrstuvwxyz"
UPPERCASE_LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIGITS = "0123456789"
SPECIAL_CHARS = "!@#$%^&*()_+-=[]{}|;:,.<>?/~"
```

**Rationale**:
- Lowercase + Uppercase: 52 options
- All digits: 10 options
- Special: 30 commonly used special characters (avoids shell escaping issues by excluding: backtick, quote, double-quote, backslash)

**Consideration**: Can be customized in future versions (e.g., user-provided charset via flag).

---

## State Transitions

No state machines. Simple flow:

1. **Receive Request** → PasswordRequest object
2. **Validate** → Reject invalid length/charset combination with error message
3. **Generate** → Sample from combined charset using `secrets.choice()`, produce Password object
4. **Return** → Output to stdout, exit with code 0

---

## Error Cases (Not Entities, but Important for Model)

| Error | Cause | Exit Code | stderr Message |
|-------|-------|-----------|---|
| `InvalidLength` | `--length` is not numeric or < 1 | 2 | `Error: Length must be a positive integer.` |
| `InvalidLength` | `--length` > 10,000 | 2 | `Error: Length must be <= 10,000.` |
| `NoCharsetSelected` | All character categories disabled | 2 | `Error: At least one character set must be enabled.` |
| `UnknownFlag` | Unrecognized flag | 2 | `Error: Unknown option: {flag}. Use --help for usage.` |
| `GenerationFailure` | Cryptographic randomness unavailable (rare) | 1 | `Error: Failed to generate password. Please try again.` |

---

## Relationships & Dependencies

```
CLI Layer
  ↓ (parses arguments)
PasswordRequest (input DTO)
  ↓ (passes to)
Generator.generate(request: PasswordRequest) → Password
  ↓ (uses)
CharacterSets (constants)
  ↓ (produces)
Password (output value object)
  ↓ (formatted to)
stdout string
```

---

## Design Principles Applied

1. **Immutable Value Objects**: Password is immutable once created (thread-safe, no side effects)
2. **Validation at Boundaries**: CLI argument parsing validates; library assumes valid input
3. **Separation of Concerns**:
   - `lib` module: Pure password generation (testable without CLI)
   - `cli` module: Argument parsing and output formatting (testable with subprocess/mocking)
   - `config` module: Character set constants
4. **No State**: Stateless design means no initialization, cleanup, or concurrency concerns
5. **Error Codes**: Follow Unix conventions (0 = success, 2 = usage error, 1 = runtime error)

---

## Type Hints (Python)

```python
from typing import Set
from dataclasses import dataclass

@dataclass(frozen=True)
class Password:
    value: str
    length: int
    charset_categories: Set[str]  # {"letters", "digits", "special"}
    
    def __post_init__(self):
        if not self.value:
            raise ValueError("Password value cannot be empty")
        if len(self.value) != self.length:
            raise ValueError("Password length mismatch")

@dataclass
class PasswordRequest:
    length: int = 12
    include_letters: bool = True
    include_digits: bool = True
    include_special: bool = False
    
    def validate(self) -> None:
        if self.length < 1 or self.length > 10000:
            raise ValueError("Length out of range")
        if not (self.include_letters or self.include_digits or self.include_special):
            raise ValueError("No character sets selected")
```

---

## Future Extensibility

- **Custom Charset**: Add `custom_charset: Optional[str]` to PasswordRequest
- **Exclusion Rules**: Add `exclude_similar: bool` to avoid confusing chars (0/O, 1/l)
- **Pronounceable Passwords**: Alternative generator that uses syllables or word lists
- **JSON Output**: Format password as JSON with metadata (for integration with other tools)
