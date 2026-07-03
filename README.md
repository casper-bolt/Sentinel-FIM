# Sentinel FIM

Sentinel FIM is a lightweight File Integrity Monitoring tool written in Python.

It creates a baseline of file hashes and later scans the same folder to detect added, modified, or deleted files.

## Features

- SHA-256 file hashing
- Baseline creation
- Detect added files
- Detect modified files
- Detect deleted files
- JSON baseline storage
- Command-line interface
- Automated tests with pytest

## Project Structure

```text
sentinel_fim/
├── cli.py
├── diff.py
├── models.py
├── scanner.py
└── storage.py


Sentinel FIM is a lightweight File Integrity Monitoring tool written in Python.

It creates a baseline of file hashes and later scans the same folder to detect added, modified, or deleted files.

## Features

- SHA-256 file hashing
- Baseline creation
- Detect added files
- Detect modified files
- Detect deleted files
- JSON baseline storage
- Command-line interface
- Automated tests with pytest

## Project Structure

```text
sentinel_fim/
├── cli.py
├── diff.py
├── models.py
├── scanner.py
└── storage.py
```

## Usage

Create a baseline:

```bash
python3 -m sentinel_fim.cli baseline .
```

Scan for changes:

```bash
python3 -m sentinel_fim.cli scan .
```

Run tests:

```bash
python3 -m pytest
```

## Example Output

```text
Baseline created: baseline.json
Files recorded: 492
```

```text
[MODIFIED] README.md
[ADDED] new_file.txt
[DELETED] old_file.txt
```

## What I Learned

This project helped me learn:

- Python package structure
- SHA-256 hashing
- JSON serialization
- File Integrity Monitoring (FIM)
- Command-line applications
- Unit testing with pytest