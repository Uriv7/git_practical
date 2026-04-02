# uriv

Simple URI validation and parsing utility.

## Features

- `is_valid_uri(uri: str) -> bool`
- `parse_uri(uri: str) -> dict`
- CLI: `python uriv.py <uri> [--show]`

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
pip install pytest
```

## Tests

```bash
pytest
```
