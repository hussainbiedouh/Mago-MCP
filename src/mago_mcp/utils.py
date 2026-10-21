"""Utility functions for running mago CLI."""
import os
import shutil
import subprocess
from pathlib import Path


def _find_mago() -> str:
    """Locate the mago executable.

    Checks the MAGO_EXE environment variable, then PATH, then the per-user
    tools directory. Raises FileNotFoundError with instructions if none of
    them turn up an executable.
    """
    override = os.environ.get("MAGO_EXE")
    if override:
        return override

    on_path = shutil.which("mago") or shutil.which("mago.exe")
    if on_path:
        return on_path

    bundled = Path.home() / ".config" / "opencode" / "tools" / "mago.exe"
    if bundled.exists():
        return str(bundled)

    raise FileNotFoundError(
        "mago executable not found. Install it from "
        "https://github.com/carthage-software/mago, or set MAGO_EXE to the "
        "full path of the executable."
    )


def mago_lint(path: str, fix: bool = False) -> str:
    """Run mago lint on PHP files."""
    cmd = [_find_mago(), "lint", path]
    if fix:
        cmd.append("--fix")

    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout + result.stderr

def mago_format(path: str, check: bool = False, diff: bool = False) -> str:
    """Format PHP code with mago."""
    cmd = [_find_mago(), "format", path]
    if check:
        cmd.append("--check")
    if diff:
        cmd.append("--diff")

    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout + result.stderr

def mago_analyze(path: str) -> str:
    """Run static analysis with mago."""
    cmd = [_find_mago(), "analyze", path]

    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout + result.stderr
