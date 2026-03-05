---
description: "Task list for Password Generator CLI Feature"
---

# Tasks: Password Generator CLI

**Input**: Design documents from `/specs/001-password-generator/`  
**Feature**: Cryptographically secure random password generator CLI  
**Tech Stack**: Python 3.11+, pytest, setuptools, argparse (stdlib only)  

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

---

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Initialize Python project structure in repository root with `src/` and `tests/` directories
- [X] T002 Create `pyproject.toml` with Python 3.11+ requirement, pytest dependency, and setuptools metadata for `password-generator` package
- [X] T003 [P] Create `src/__init__.py` marking src/ as package root
- [X] T004 [P] Create `src/__version__.py` with version variable `__version__ = "0.1.0"`
- [X] T005 [P] Create `tests/__init__.py` marking tests/ as package root
- [X] T006 [P] Create `tests/conftest.py` with pytest fixtures for CLI subprocess testing
- [X] T007 Create `README.md` with basic feature description and quickstart link

**Checkpoint**: Python project initialized with packaging configuration

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

⚠️ **CRITICAL**: No user story work can begin until this phase is complete

- [X] T008 Create `src/config.py` with CharacterSets constants (LOWERCASE_LETTERS, UPPERCASE_LETTERS, DIGITS, SPECIAL_CHARS) as defined in data-model.md
- [X] T009 [P] Create `src/lib.py` module structure with stub functions for `generate()` and `validate_request()` (function signatures only, no implementation)
- [X] T010 [P] Create `src/cli.py` module structure with stub functions for `parse_args()` and `main()` (function signatures only, no implementation)
- [X] T011 Create pytest configuration in `pyproject.toml` with test discovery patterns and coverage settings

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Generate random password (Priority: P1) 🎯 MVP

**Goal**: Users can run `password-gen` and receive a randomly generated 12-character password containing letters and digits. Goal is core password generation functionality working end-to-end.

**Independent Test**: Execute `password-gen` with no arguments and verify 12-character output containing only letters (a-z, A-Z) and digits (0-9).

### Contract Tests for User Story 1 (TDD: Write First)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T012 [P] [US1] Create `tests/contract/test_cli.py` with contract test for default invocation: `password-gen` with no args returns 12-char password to stdout, exit code 0
- [X] T013 [P] [US1] Add contract test for `password-gen --length 20` returns 20-character password to stdout, exit code 0
- [X] T014 [P] [US1] Add contract test for `password-gen -l 16 --special` returns 16-character password containing special characters, exit code 0
- [X] T015 [P] [US1] Add contract test for password contains only valid characters from selected charset (no whitespace or control chars)

### Integration Tests for User Story 1

- [X] T016 [P] [US1] Create `tests/integration/test_e2e.py` with end-to-end test: invoke library `generate(PasswordRequest)` and verify Password object returned with correct length and charset
- [X] T017 [P] [US1] Add integration test for multiple invocations produce different passwords (verify randomness)

### Unit Tests for User Story 1

- [X] T018 [P] [US1] Create `tests/unit/test_password_generation.py` with unit test for `generate()` function returns Password object with matching length
- [X] T019 [P] [US1] Add unit test for generated password contains only characters from requested charset
- [X] T020 [P] [US1] Add unit test for default PasswordRequest (no args) creates 12-length request with letters=True, digits=True, special=False
- [X] T021 [P] [US1] Add unit test for empty password request raises ValueError

### Implementation for User Story 1

- [X] T022 [P] [US1] Define `Password` dataclass in `src/lib.py` with fields `value: str`, `length: int`, `charset_categories: Set[str]` and frozen=True (immutable)
- [X] T023 [P] [US1] Define `PasswordRequest` dataclass in `src/lib.py` with fields `length: int = 12`, `include_letters: bool = True`, `include_digits: bool = True`, `include_special: bool = False`
- [X] T024 [US1] Implement `validate_request()` function in `src/lib.py` to validate PasswordRequest (length 1-10000, at least one charset selected) and raise ValueError with descriptive message on invalid input
- [X] T025 [US1] Implement core `generate()` function in `src/lib.py`: takes PasswordRequest, builds charset from selected categories, samples length times using `secrets.choice()`, returns Password object (depends on T022, T023, T024)
- [X] T026 [US1] Implement `parse_args()` function in `src/cli.py` using argparse to parse CLI arguments: `--length/-l`, `--special/-s`, `--no-letters`, `--no-digits`, `--help/-h`, `--version/-v`
- [X] T027 [US1] Implement `main()` function in `src/cli.py`: parse arguments, create PasswordRequest, call `lib.generate()`, print password to stdout, exit with code 0 on success
- [X] T028 [US1] Create console script entry point in `pyproject.toml` [project.scripts] section: `password-gen = "password_generator.cli:main"`

**Checkpoint**: User Story 1 fully functional - `password-gen` generates passwords end-to-end, all tests passing

---

## Phase 4: User Story 2 - Validate input parameters (Priority: P2)

**Goal**: Users providing invalid arguments receive clear errors via stderr with appropriate exit codes (exit code 2 for user error).

**Independent Test**: Invoke `password-gen --length abc` and verify error message printed to stderr with exit code 2.

### Contract Tests for User Story 2 (TDD: Write First)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T029 [P] [US2] Create contract test in `tests/contract/test_cli.py` for non-numeric length: `password-gen --length abc` returns error to stderr with exit code 2
- [X] T030 [P] [US2] Add contract test for length = 0: `password-gen --length 0` returns error to stderr "Length must be at least 1" with exit code 2
- [X] T031 [P] [US2] Add contract test for length > 10000: `password-gen --length 10001` returns error "Length must not exceed 10000" to stderr with exit code 2
- [X] T032 [P] [US2] Add contract test for no charsets selected: `password-gen --no-letters --no-digits` returns error to stderr with exit code 2
- [X] T033 [P] [US2] Add contract test for unknown flag: `password-gen --unknown-flag` returns usage error to stderr with exit code 2

### Unit Tests for User Story 2

- [X] T034 [P] [US2] Create unit tests in `tests/unit/test_validation.py` for `validate_request()` function: verify ValueError raised for length < 1
- [X] T035 [P] [US2] Add unit test for ValueError raised for length > 10000
- [X] T036 [P] [US2] Add unit test for ValueError raised when all charsets disabled (include_letters=False, include_digits=False, include_special=False)
- [X] T037 [P] [US2] Add unit test for valid request passes validation without error

### Implementation for User Story 2

- [X] T038 [US2] Enhance `validate_request()` to validate length range 1-10000, raise ValueError with user-friendly message (depends on foundation)
- [X] T039 [US2] Enhance `validate_request()` to validate at least one charset selected, raise ValueError if all disabled (depends on T038)
- [X] T040 [US2] Update `parse_args()` to handle invalid length format gracefully, catch ValueError from argparse and return None or raise with message (depends on T026)
- [X] T041 [US2] Update `main()` in `src/cli.py` to catch ValueError from `validate_request()`, print error to stderr, exit with code 2 (depends on T027)
- [X] T042 [US2] Update `main()` to catch argparse errors and print usage to stderr with exit code 2

**Checkpoint**: Input validation working - invalid CLI invocations rejected with clear errors and exit code 2

---

## Phase 5: User Story 3 - Display help information (Priority: P3)

**Goal**: Users can request help via `--help` flag and version via `--version` flag with descriptive output.

**Independent Test**: Invoke `password-gen --help` and `password-gen --version` and verify appropriate output to stdout with exit code 0.

### Contract Tests for User Story 3 (TDD: Write First)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T043 [P] [US3] Create contract test in `tests/contract/test_cli.py` for help flag: `password-gen --help` prints usage to stdout and exits with code 0
- [X] T044 [P] [US3] Add contract test for short help flag: `password-gen -h` prints same usage to stdout and exits with code 0
- [X] T045 [P] [US3] Add contract test for version flag: `password-gen --version` prints "password-generator 0.1.0" to stdout and exits with code 0
- [X] T046 [P] [US3] Add contract test for short version flag: `password-gen -v` prints same version to stdout and exits with code 0

### Implementation for User Story 3

- [X] T047 [US3] Configure argparse in `parse_args()` with proper help text for each argument (already partially done in T026, enhance descriptions)
- [X] T048 [US3] Update `parse_args()` to automatically handle `--version` flag by reading `__version__` from `src/__version__.py` using argparse `version` action
- [X] T049 [US3] Verify help output includes all options and examples as specified in contracts/cli.md

**Checkpoint**: Help and version information available - users can self-serve documentation via flags

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final quality checks, documentation, deployment readiness

- [X] T050 Create comprehensive `README.md` with:
  - Feature description and use cases
  - Installation instructions (pip install -e ., or future PyPI)
  - Quick usage examples (default, --length, --special options)
  - Link to quickstart.md
  - Development/testing instructions

- [X] T051 [P] Run full test suite: `pytest tests/` and verify all tests passing with coverage report
- [X] T052 [P] Verify all contract tests pass (CLI behavior matches contracts/cli.md exactly)
- [X] T053 [P] Verify all integration tests pass (end-to-end library → CLI flow)
- [X] T054 [P] Verify all unit tests pass (library functions in isolation)

- [X] T055 Create `CHANGELOG.md` with entry for v0.1.0 (initial release):
  - Features: Core password generation (P1), Input validation (P2), Help/version (P3)
  - No breaking changes (initial release)

- [X] T056 [P] Test password generation performance: Verify 1000-char password generation completes in <1 second
- [X] T057 [P] Manual smoke test: Run `password-gen` multiple times and verify randomness and format

- [X] T058 Update `pyproject.toml` with:
  - Correct author/maintainer info
  - Description: "Cryptographically secure random password generator CLI"
  - Keywords: "password, generator, cli, random"
  - License: NEEDS CLARIFICATION (add when defined)
  - Repository URL: NEEDS CLARIFICATION (add when defined)

- [X] T059 Create `.gitignore` for Python project:
  - `__pycache__/`, `*.pyc`, `*.pyo`
  - `.pytest_cache/`, `.coverage`
  - `build/`, `dist/`, `*.egg-info/`
  - `.venv/`, `venv/`

- [X] T060 [P] Tag release: `git tag -a v0.1.0 -m "Initial release: Password Generator CLI"` and push tag

**Checkpoint**: All tasks complete - Feature ready for release as 0.1.0

---

## Task Dependencies

### Dependency Map

```
Phase 1 (Setup)
  ↓
Phase 2 (Foundational)
  ├→ Phase 3 (US1: Generate password) [MVP CORE]
  │  ├→ Phase 4 (US2: Validation) [depends on US1 core functions]
  │  └→ Phase 5 (US3: Help/version) [independent of US1/US2]
  └→ Phase 6 (Polish) [depends on all user stories complete]
```

### Story Completion Order

1. **US1 (P1)**: Core password generation - BLOCKS everything else
2. **US2 (P2)**: Input validation - Depends on US1 library functions
3. **US3 (P3)**: Help/version - Independent, can run parallel with US2
4. **Polish**: Quality gates, documentation, release

### Parallel Execution Opportunities

**Within Phase 3 (US1)**:
- Contract tests (T012-T015) can be written in parallel ✓
- Integration tests (T016-T017) can be written parallel with contracts ✓
- Unit tests (T018-T021) can be written parallel with all tests ✓
- Models (T022-T023) can be defined parallel with tests ✓
- Implementation tasks (T024-T028) have dependencies: T022/T023 → T024 → T025 → T026 → T027

**Within Phase 4 (US2)**:
- Contract tests (T029-T033) can be written in parallel ✓
- Unit tests (T034-T037) can be written parallel with contracts ✓
- Implementation (T038-T042): Sequential, builds on US1

**Within Phase 5 (US3)**:
- Contract tests (T043-T046) can be written in parallel ✓
- Implementation (T047-T049): Sequential, builds on US1

**Within Phase 6 (Polish)**:
- Tasks T051-T057 can run in parallel (different areas) ✓

---

## Independent Test Criteria by Story

### US1: Generate Random Password
✅ **Criteria**: 
- `password-gen` with no args outputs 12-char password to stdout
- Password contains only a-z, A-Z, 0-9 (no special chars by default)
- Exit code 0
- Runs independently from US2/US3

### US2: Validate Input Parameters
✅ **Criteria**:
- Invalid `--length` values rejected with exit code 2
- Error messages written to stderr
- Valid requests from US1 still work
- Runs independently from US3 (depends on US1)

### US3: Display Help Information
✅ **Criteria**:
- `--help` displays full usage and examples
- `--version` displays "password-generator 0.1.0"
- Exit code 0 for both
- Runs independently from US1/US2

---

## Suggested MVP Scope

**Minimum Viable Product**: Implement **Phase 1 + Phase 2 + Phase 3 only**

- ✅ Project initialized
- ✅ Core password generation working (TDD: contract + integration + unit tests)
- ✅ Default behavior: 12-char password with letters + digits
- ✅ Custom length support: `--length` flag
- ✅ Special characters support: `--special` flag
- ✅ Deploy as v0.1.0

**Phase 4 (US2) + Phase 5 (US3)** can be added in v0.2.0 if time-constrained.

Actually, US2 validation is CRITICAL for MVP (prevent misuse). Suggested MVP: **Phase 1 + 2 + 3 + 4**.

**Full Release (v0.1.0)**: All 6 phases complete.

---

## Success Metrics (Gating)

- ✅ All contract tests pass (CLI matches contracts/cli.md)
- ✅ All unit tests pass
- ✅ All integration tests pass
- ✅ 100% of user story acceptance scenarios pass
- ✅ Password generation always outputs exactly the requested length
- ✅ No passwords contain whitespace or control characters
- ✅ Performance: <1 second for 1000-char passwords
- ✅ CLI help displays all options with examples
- ✅ Invalid inputs produce clear error messages with exit code 2
