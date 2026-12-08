# Trainee Gradebook CLI

A Python command-line application for managing trainee records. It supports loading records from text files, validating scores, assigning grades, displaying reports, saving and restoring data using JSON, and fetching supplementary information from a public API.

## Features

- **Load records:** Read trainee records from a text file.
- **Add trainees:** Add individual trainee records with score validation.
- **List records:** Display trainees sorted by score in descending order.
- **Filter records:** Display only passing trainees using `--passing`.
- **Generate reports:** Calculate total trainees, average score, minimum score, maximum score, and grade distribution.
- **Fetch information:** Retrieve supplementary user information from a public API.
- **JSON persistence:** Save and restore trainee records between CLI executions.
- **Error handling:** Custom exceptions and graceful handling of invalid records and API failures.
- **Automated testing:** Pytest tests with mocked API requests.

## Project Structure

```text
PYTHON_PDF_DAY_15/
│
├── gradebook/
│   ├── __init__.py
│   ├── errors.py
│   ├── models.py
│   ├── parsing.py
│   ├── reports.py
│   ├── services.py
│   └── storage.py
│
├── tests/
│   ├── test_cli.py
│   ├── test_errors.py
│   ├── test_models_serialization.py
│   ├── test_parsing.py
│   ├── test_reports.py
│   ├── test_services.py
│   └── test_storage.py
│
├── cli.py
├── trainees.txt
├── requirements.txt
├── README.md
└── .env.example
```

## Technologies Used

- Python
- argparse
- Dataclasses
- pathlib
- JSON
- Requests
- Logging
- Pytest
- Mypy
- Pytest-Cov

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd PYTHON_PDF_DAY_15
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## CLI Usage

All commands are executed from the project root directory.

### 1. Load trainee records

Load records from a text file:

```bash
python cli.py load trainees.txt
```

The application reads valid records, skips malformed records with a warning, and saves the imported records to `gradebook.json`.

**Input format (`trainees.txt`):**

```text
Althaf,90
Anu,85
Rahul,75
David,45
John,invalid
```

### 2. Add a trainee

```bash
python cli.py add Althaf 90
```

The score is validated before the record is added and saved.

Scores outside the range 0–100 are rejected.

### 3. List all trainees

```bash
python cli.py list
```

Displays records sorted by score in descending order.

### 4. List passing trainees only

```bash
python cli.py list --passing
```

Displays only trainees who have not received grade F.

### 5. Generate a report

```bash
python cli.py report
```

Displays:

- Total number of trainees
- Average score
- Minimum score
- Maximum score
- Grade distribution

### 6. Fetch supplementary information

```bash
python cli.py fetch 3
```

Fetches supplementary user information from:

`https://jsonplaceholder.typicode.com/users/{id}`

The application handles timeout, connection, HTTP, and other request errors gracefully.

An internet connection is required for this command.

### 7. Save records to JSON

```bash
python cli.py save backup.json
```

Saves the current gradebook records to the specified JSON file.

### 8. Restore records from JSON

```bash
python cli.py load-state backup.json
```

Restores records from the specified JSON file and updates the default `gradebook.json` state.

## Data Persistence

The application uses JSON for persistent storage.

- `gradebook.json` is the default state file.
- Records added through the `add` command are saved automatically.
- Records imported through `load` are saved automatically.
- `list` and `report` retrieve records from the saved state.
- `save` creates a JSON backup.
- `load-state` restores a backup into the default state.

This allows trainee records to remain available across separate CLI executions.

## Testing

The project uses pytest for automated testing.

### Run all tests

```bash
python -m pytest tests/ -v
```

### Run tests with coverage

```bash
python -m pytest tests/ --cov=gradebook --cov=cli --cov-report=term-missing
```

### Test coverage

The completed test suite contains 47 tests.

| Module | Coverage |
|---|---:|
| cli.py | 100% |
| errors.py | 100% |
| models.py | 100% |
| parsing.py | 100% |
| reports.py | 100% |
| services.py | 100% |
| storage.py | 100% |
| **Overall** | **100%** |

API requests are mocked during testing, so the test suite does not depend on an active internet connection.

## Static Type Checking

Mypy is used to identify type-related issues.

Run:

```bash
python -m mypy gradebook cli.py tests/
```

The project currently passes mypy without reported issues.

## Error Handling

The application uses a custom exception hierarchy:

- `GradebookError`: Base exception for the application.
- `RecordFormatError`: Handles malformed trainee records.
- `ScoreRangeError`: Handles scores outside the permitted range.

Invalid records encountered during file loading are skipped with a warning. CLI-level application errors are displayed through standard error.

## Learning Outcomes

This project integrates concepts covered during the Python Sprint 1 program:

- Object-oriented programming and dataclasses
- Custom exception handling
- File handling and pathlib
- Modules and package organization
- JSON serialization and deserialization
- HTTP requests and API integration
- Logging
- Command-line interfaces using argparse
- Unit testing with pytest
- Mocking external API requests
- Static type checking with mypy
- Code coverage and quality checks

## Project Status

**Sprint 1 Capstone — Completed**

- All seven CLI command forms implemented.
- 47 automated tests passing.
- 100% code coverage across the package and CLI.
- Mypy reports no issues in 15 source files.
