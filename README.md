# SaaS Support Workflow Assistant

A Python-based SaaS support workflow application that helps support teams organize customer tickets, identify common issues, analyze API errors, and prepare customer response drafts.

## Project Overview

The SaaS Support Workflow Assistant demonstrates how customer support workflows can be streamlined using Python automation and a simple web interface.

It combines ticket management, rule-based issue classification, troubleshooting suggestions, and automated response drafting.

## Key Features

- **Ticket Management:** Create, view, and track customer support tickets.
- **Automatic Classification:** Categorize tickets based on issue descriptions.
- **Priority Detection:** Identify ticket priority as High, Medium, or Low.
- **API Error Analysis:** Detect HTTP status codes and provide troubleshooting suggestions.
- **Response Drafting:** Generate suggested customer responses for support agents.
- **Human Review:** Allow support agents to review response drafts before sending.
- **Status Tracking:** Manage ticket progress through the dashboard.
- **Automated Testing:** Validate application, database, and classification logic using Pytest.

## Technology Stack

- Python
- Flask
- SQLite
- HTML
- CSS
- Pytest
- GitHub Actions

## Project Structure

```text
saas-support-workflow-assistant/
├── .github/workflows/tests.yml
├── static/
│   └── style.css
├── templates/
│   ├── analysis.html
│   └── dashboard.html
├── tests/
│   ├── test_app.py
│   ├── test_database.py
│   └── test_ticket_analyzer.py
├── app.py
├── database.py
├── ticket_analyzer.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Krishna435348/saas-support-workflow-assistant.git
cd saas-support-workflow-assistant
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
python app.py
```

6. Open in your browser:

```text
http://127.0.0.1:5000
```

## Run Automated Tests

```bash
python -m pytest -v
```

**Latest local test result:** 23 tests passed.

GitHub Actions automatically runs the test suite when code is pushed to the repository or a pull request is opened.

## Purpose

This project demonstrates practical skills in Python development, SaaS support workflows, ticket management, API troubleshooting, database operations, automated testing, and CI/CD.

**Note:** This is a demonstration application. Customer response drafts require human review before being sent.## Application Screenshots

### Support Dashboard
![Support Dashboard](screenshots/dashboard.png)

### Ticket Analysis and Response Draft
![Ticket Analysis](screenshots/analysis.png)