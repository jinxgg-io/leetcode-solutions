# CLI Project

A sample command line Python application with proper project structure.

## Installation

### Development Installation

```bash
# Clone or navigate to the project directory
cd cli_project

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode with dev dependencies
pip install -e ".[dev]"
```

### Regular Installation

```bash
pip install .
```

## Usage

After installation, you can use the CLI tool:

```bash
# Show help
cli-project --help

# Say hello
cli-project hello

# Say hello to someone specific
cli-project hello Alice

# Use verbose mode
cli-project --verbose hello Bob
```

## Development

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
black src/ tests/
```

### Type Checking

```bash
mypy src/
```

### Linting

```bash
flake8 src/ tests/
```

## Project Structure

```
cli_project/
├── src/
│   └── cli_project/
│       ├── __init__.py
│       ├── main.py
│       └── core.py
├── tests/
│   ├── __init__.py
│   └── test_core.py
├── docs/
├── pyproject.toml
├── setup.cfg
├── setup.py
└── README.md
```
