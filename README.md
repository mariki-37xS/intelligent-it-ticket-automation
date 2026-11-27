# Intelligent IT Ticket Automation System

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Tests](https://github.com/mariki-37xS/intelligent-it-ticket-automation/actions/workflows/python-tests.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-green)

## Project Overview

A Python-based IT support automation system designed to simulate enterprise IT Service Management (ITSM) workflows.

The system uses rule-based automation to classify incidents, assign priorities, recommend troubleshooting steps, and determine escalation requirements.

## Key Features

- Automated IT ticket classification
- Incident prioritization
- Escalation recommendations
- Security incident detection
- Ransomware classification
- Automated troubleshooting recommendations
- Human review workflow
- Automated testing with GitHub Actions

## Technologies Used

- Python 3.12
- Git and GitHub
- GitHub Codespaces
- GitHub Actions
- Python unittest
- YAML
- ITSM principles

## System Workflow

1. User submits an IT issue.
2. System analyzes the description.
3. Ticket category is assigned.
4. Incident priority is determined.
5. Escalation recommendations are generated.
6. Troubleshooting steps are provided.
7. Ticket is marked as pending review.

## Project Structure

| File | Purpose |
|---|---|
| main.py | Main application |
| classifier.py | Ticket classification |
| priority.py | Priority and escalation logic |
| recommendations.py | Troubleshooting engine |
| test_system.py | Automated unit tests |
| python-tests.yml | GitHub Actions workflow |

## Example Security Incident

Input: Company-wide ransomware attack affecting all users.

Output:

- Category: Security Incident
- Priority: P1 - Critical
- Escalation: Immediate escalation to incident manager
- Status: Pending review

## Running the Application

```bash
python main.py
```

## Running Automated Tests

```bash
python -m unittest discover -v
```

## Testing Results

- 9 automated tests
- 9 passed
- 0 failures
- 100% test pass rate
- Successful GitHub Actions CI workflow

## Skills Demonstrated

- Python programming
- IT incident management
- Technical troubleshooting
- Software debugging
- Regression testing
- Continuous integration
- Version control
- Security incident classification

## Future Improvements

- ServiceNow API integration
- AI-powered ticket classification
- Web-based support dashboard
- Ticket history and reporting
- Database integration

## Career Alignment

This portfolio project demonstrates foundational skills relevant to IT Support, AI Support, ServiceNow, ITSM, and application support roles.

## License

MIT License.
