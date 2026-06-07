# Outreach Automation Pipeline

## Overview

This project is a fully automated cold outreach pipeline built in Python.

The system accepts a single company domain as input and automatically:

1. Finds similar companies
2. Finds decision makers
3. Resolves emails
4. Sends personalized outreach emails

The pipeline is fully modular and each stage feeds directly into the next without manual intervention.

---

## Technologies Used

* Python
* Requests
* dotenv
* REST APIs
* CLI Automation

---

## Project Structure

```bash
outreach-automation/
│
├── main.py
├── services/
│   ├── ocean.py
│   ├── prospeo.py
│   └── brevo.py
│
├── templates/
├── requirements.txt
└── README.md
```

---

## Features

* End-to-end automation
* Modular service architecture
* Safety checkpoint before sending emails
* Easy API replacement
* Error handling
* Mock services for testing

---

## How to Run

```bash
python main.py
```

Enter a company domain when prompted.

---

## Future Improvements

* Real API integrations
* CSV exports
* Retry handling
* Async execution
* Email analytics
