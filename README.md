# GitHub Profile Analyzer

## Week 01 — Project 04

A Python application that fetches public GitHub profile information using the GitHub REST API. The application displays profile details, saves reports in TXT and JSON formats, logs program activity, and includes automated tests with pytest.

---

## Features

- Fetch GitHub profile information using the GitHub REST API
- Display profile information in the terminal
- Save reports as TXT files
- Save reports as JSON files
- Automatic report generation inside the `reports` folder
- Logging support
- Error handling
- Automated testing with pytest
- Modular project structure

---

## Technologies Used

- Python 3.12
- requests
- pathlib
- json
- logging
- pytest

---

## Project Structure

```text
GitHub-Profile-Analyzer/
│
├── logs/
│   └── app.log
│
├── reports/
│   ├── octocat_profile.json
│   └── octocat_profile.txt
│
├── src/
│   ├── __init__.py
│   ├── api.py
│   ├── formatter.py
│   ├── logger.py
│   └── report.py
│
├── tests/
│   ├── conftest.py
│   └── test_api.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/GitHub-Profile-Analyzer.git
```

Go to the project folder

```bash
cd GitHub-Profile-Analyzer
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application

```bash
python main.py
```

Example

```text
Enter GitHub username: octocat
```

The application will:

- Fetch GitHub profile information
- Display the profile in the terminal
- Save a TXT report
- Save a JSON report
- Create log entries

---

## Running Tests

```bash
pytest
```

Expected output

```text
==================== 2 passed ====================
```

---

## Screenshots

### Terminal Output

![Terminal Output](assets/terminal-output.png)

---

### Pytest Results

![Pytest Results](assets/pytest-results.png)

---

### Reports (JSON)

![Reports JSON](assets/reports-folder-JSON.png)

---

### Reports (TXT)

![Reports TXT](assets/reports-folder-TXT.png)

---

### Application Log

![Application Log](assets/app-log.png)

---

## What I Learned

- REST API fundamentals
- HTTP GET requests
- Working with JSON data
- Using the requests library
- Exception handling
- Logging
- Creating reports
- Project organization
- Unit testing with pytest
- Working with Git and GitHub

---

## License

This project was developed for educational purposes as part of the AI Automation Engineer Bootcamp.