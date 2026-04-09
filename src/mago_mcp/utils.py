"""Utility functions for running mago CLI."""
import subprocess
import os

# Find mago - check multiple possible locations
POSSIBLE_MAGO_PATHS = [
    r"C:\Users\Hussain\.config\opencode\tools\mago.exe",
    "mago",  # If in PATH
]

MAGO_EXE = None
for path in POSSIBLE_MAGO_PATHS:
    if os.path.exists(path):
        MAGO_EXE = path
        break

# Default to "mago" if not found (will use PATH)
if not MAGO_EXE:
    MAGO_EXE = "mago"

def mago_lint(path: str, fix: bool = False) -> str:
    """Run mago lint on PHP files."""
    cmd = [MAGO_EXE, "lint", path]
    if fix:
        cmd.append("--fix")
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout + result.stderr

def mago_format(path: str, check: bool = False, diff: bool = False) -> str:
    """Format PHP code with mago."""
    cmd = [MAGO_EXE, "format", path]
    if check:
        cmd.append("--check")
    if diff:
        cmd.append("--diff")
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout + result.stderr

def mago_analyze(path: str) -> str:
    """Run static analysis with mago."""
    cmd = [MAGO_EXE, "analyze", path]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout + result.stderr