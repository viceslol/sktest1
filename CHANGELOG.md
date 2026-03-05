# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2024-01-XX

### Added
- Initial release of password generator CLI
- Cryptographically secure password generation using Python's `secrets` module
- Configurable password length (default: 12 characters)
- Optional special character inclusion
- Character set exclusion options (`--no-letters`, `--no-digits`)
- Cross-platform CLI interface (Linux, macOS, Windows)
- Comprehensive test suite (unit, contract, integration tests)
- Library-first architecture for reusability
- Help and version flags

### Technical Details
- Python 3.11+ requirement
- Uses stdlib only (no external dependencies)
- Test-driven development approach
- Semantic versioning (0.1.0)
- setuptools packaging
- pytest for testing with coverage reporting

### Security
- Cryptographically secure randomness via `secrets.choice()`
- No storage of generated passwords
- Input validation prevents insecure configurations