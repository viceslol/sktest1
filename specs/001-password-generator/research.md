# Research: Password Generator CLI

**Phase**: 0 (Research & Clarification)  
**Date**: 2026-03-05  
**Feature**: Password Generator CLI (001-password-generator)

---

## Research Question 1: Language/Platform Selection

### Decision: Python 3.11+

### Rationale
- **Crypto Support**: Python's `secrets` module (stdlib) provides cryptographically secure randomness and is specifically designed for password generation use cases
- **CLI Simplicity**: `argparse` (stdlib) makes CLI argument parsing trivial and familiar to Python developers
- **Cross-Platform**: Works seamlessly on Linux, macOS, Windows without platform-specific code
- **Low Barrier to Entry**: Simple language suitable for a low-complexity CLI tool (200-500 LOC target)
- **Rapid Development**: Aligns with "start simple" principle; Python enables quick iteration
- **Testing**: `pytest` is industry-standard; lightweight and powerful for this scope

### Alternatives Considered
- **Go**: Would also be excellent (simple, fast, single binary). Rejected in favor of Python for lower complexity and faster to write.
- **Rust**: Overkill for this use case; higher cognitive load for the problem size.
- **Node.js**: Viable, but less idiomatic for system utilities; would require `crypto` module and npm/yarn dependency management.

---

## Research Question 2: Dependencies & Cryptographic Libraries

### Decision: Python Stdlib Only

### Rationale
- **`secrets` module**: Built into Python 3.6+, designed specifically for security-sensitive random generation
- **No External Deps**: Reduces friction, simplifies deployment, adheres to "simplicity" principle
- **Sufficient**: The password generation task (sampling from character sets) is simple enough that stdlib is ideal
- **Security**: No third-party supply chain risk; Python core team maintains `secrets` with security backports

### Alternatives Considered
- **`random` module**: Explicitly NOT RECOMMENDED for passwords (cryptographically weak)
- **`cryptography` package**: Overkill for password generation; `secrets` is the right tool here
- **External random libraries**: Unnecessary; `secrets.choice()` and `secrets.randbelow()` are precisely what we need

---

## Research Question 3: Testing Framework

### Decision: pytest + Mock/Fixtures

### Rationale
- **Industry Standard**: Widely used in Python community for CLI and library tests
- **Fixtures**: Built-in parameterization and setup/teardown make contract and integration tests clean
- **Simplicity**: Minimal boilerplate compared to unittest
- **CLI Testing**: Can easily mock stdout/stderr or use subprocess calls for contract tests

### Test Strategy
- **Unit tests** (`tests/unit/`): Test generation logic with seeded output where applicable
- **Contract tests** (`tests/contract/`): Test CLI interface (exit codes, error messages, output format)
- **Integration tests** (`tests/integration/`): Test library → CLI flow end-to-end

### Alternative Considered
- **unittest**: Python's built-in; simpler for very small codebases but pytest is more ergonomic at any scale > trivial

---

## Research Question 4: Versioning & Semantic Versioning

### Decision: Semantic Versioning (MAJOR.MINOR.PATCH)

### Rationale
- **Standard Practice**: MAJOR.MINOR.PATCH is widely recognized
- **Initial Release**: Start at 0.1.0 (not 1.0.0 until feature-complete and stable)
- **Version File**: Store version in `src/__version__.py` and reference in setup, CLI `--version`
- **Tagging**: Use Git tags: `v0.1.0`, `v0.2.0`, etc.

### Rules
- **MAJOR**: Breaking changes to CLI interface (e.g., flag removal or semantics change)
- **MINOR**: New features (e.g., new flag) that don't break existing behavior
- **PATCH**: Bug fixes

---

## Research Question 5: Logging & Observability

### Decision: Simple stderr Logging (No External Logs)

### Rationale
- **CLI Use Case**: Logging to files is unnecessary for a CLI tool
- **Error Output**: Errors → stderr (already required by spec)
- **Debug Mode**: Optional `--verbose` or `--debug` flag writes diagnostic info to stderr
- **Simplicity**: Aligns with "start simple" principle; avoid over-engineering

### Implementation
- Errors: Write user-friendly messages to stderr, exit with code 1 or 2
- Optional verbose mode: May add later if users request; not in MVP

---

## Technical Stack Summary

| Component | Choice | Rationale |
|-----------|--------|-----------|
| **Language** | Python 3.11+ | Stdlib-first, simple, cross-platform |
| **CLI Framework** | `argparse` (stdlib) | Built-in, no external deps |
| **Crypto** | `secrets` (stdlib) | Designed for passwords, secure |
| **Testing** | `pytest` | Industry standard, ergonomic |
| **Versioning** | Semantic (MAJOR.MINOR.PATCH) | Standard practice; start at 0.1.0 |
| **Build/Package** | setuptools + pyproject.toml | Standard Python packaging |
| **Storage** | N/A | Stateless generation |
| **Observability** | stderr + optional --verbose | Minimal, CLI-appropriate |

---

## Resolved Clarifications

✅ **Language/Version**: Python 3.11+  
✅ **Primary Dependencies**: None (stdlib only)  
✅ **Testing**: pytest with unit/contract/integration organization  
✅ **Versioning**: Semantic Versioning, starting at 0.1.0  
✅ **Observability**: stderr + optional --verbose flag  

---

## Next Steps (Phase 1)

1. Define data model (character sets, password entity)
2. Define CLI contract (exit codes, error codes, output format)
3. Create quickstart.md with examples
4. Begin implementation with TDD (write contract tests first)
