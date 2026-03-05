import subprocess
import sys
from pathlib import Path
from typing import List

import pytest


@pytest.fixture
def project_root():
    """Return the project root directory."""
    return Path(__file__).parent.parent


@pytest.fixture
def cli_command(project_root):
    """Return the command to run the CLI."""
    if sys.platform == "win32":
        return [sys.executable, "-m", "password_generator.cli"]
    else:
        return [sys.executable, "-m", "password_generator.cli"]


@pytest.fixture
def run_cli(cli_command, project_root):
    """Fixture to run CLI commands and return result."""
    def _run(args: List[str], cwd=None, input=None):
        cmd = cli_command + args
        result = subprocess.run(
            cmd,
            cwd=cwd or project_root,
            input=input,
            text=True,
            capture_output=True,
        )
        return result
    return _run