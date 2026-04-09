# Mago MCP Server

A Model Context Protocol (MCP) server that provides Mago PHP linter, formatter, and analyzer tools for AI assistants.

## Features

- **mago_lint** - Run mago linter on PHP files
- **mago_format** - Format PHP code with mago
- **mago_analyze** - Static analysis for bug detection

## Prerequisites

- **Mago** - The PHP toolchain (linter, formatter, analyzer)

  Install via one of:

  ```bash
  # macOS/Linux (recommended)
  curl --proto '=https' --tlsv1.2 -sSf https://carthage.software/mago.sh | bash

  # Specific version
  curl --proto '=https' --tlsv1.2 -sSf https://carthage.software/mago.sh | bash -s -- --version=1.18.1

  # Via Homebrew (macOS/Linux)
  brew install mago

  # Via Cargo (if you have Rust installed)
  cargo install mago-linter mago-formatter mago-analyzer
  ```

  Or download from: https://github.com/carthage-software/mago/releases

  Note: This MCP server expects `mago.exe` (Windows) or `mago` (Unix) to be in your PATH or at:
  - `C:\Users\<you>\.config\opencode\tools\mago.exe`
  - Or any location in your PATH

## Installation

### Setup

```bash
# Clone the repository
git clone https://github.com/hussainbiedouh/Mago-MCP.git
cd Mago-MCP

# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Install
pip install -e .
```

## Usage

### Run the MCP Server

```bash
mago-mcp
```

Or with Python:

```bash
python -m mago_mcp
```

### Configuration

Configure in your MCP client (e.g., OpenCode):

```json
{
  "mcp": {
    "mago-mcp": {
      "type": "local",
      "command": ["path/to/.venv/Scripts/python.exe", "-m", "mago_mcp"]
    }
  }
}
```

## Tools

### mago_lint

Run mago linter on PHP files.

```json
{
  "name": "mago_lint",
  "arguments": {
    "path": "src/",
    "fix": false
  }
}
```

### mago_format

Format PHP code.

```json
{
  "name": "mago_format",
  "arguments": {
    "path": "src/",
    "check": false,
    "diff": false
  }
}
```

### mago_analyze

Run static analysis.

```json
{
  "name": "mago_analyze",
  "arguments": {
    "path": "src/"
  }
}
```

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Lint
ruff check .
```

## License

MIT
