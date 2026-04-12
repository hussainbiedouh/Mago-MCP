"""Utility functions for running mago CLI."""
import subprocess
import os

POSSIBLE_MAGO_PATHS = [
    r"C:\Users\Hussain\.config\opencode\tools\mago.exe",
    "mago",
]

MAGO_EXE = None
for path in POSSIBLE_MAGO_PATHS:
    if os.path.exists(path):
        MAGO_EXE = path
        break

if not MAGO_EXE:
    MAGO_EXE = "mago"

def _run_mago(cmd: list[str]) -> str:
    """Run mago command with proper encoding handling."""
    result = subprocess.run(
        cmd,
        capture_output=True,
        encoding='utf-8',
        errors='replace'
    )
    return result.stdout + result.stderr

def mago_lint(path: str, fix: bool = False) -> str:
    """Run mago lint on PHP files."""
    cmd = [MAGO_EXE, "lint", path]
    if fix:
        cmd.append("--fix")
    return _run_mago(cmd)

def mago_format(path: str, check: bool = False, diff: bool = False) -> str:
    """Format PHP code with mago."""
    cmd = [MAGO_EXE, "format", path]
    if check:
        cmd.append("--check")
    if diff:
        cmd.append("--diff")
    return _run_mago(cmd)

def mago_analyze(path: str) -> str:
    """Run static analysis with mago."""
    cmd = [MAGO_EXE, "analyze", path]
    return _run_mago(cmd)