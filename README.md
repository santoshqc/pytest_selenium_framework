 # Pytest Automation Framework

## 📌 Overview

This project demonstrates a sample automation framework built using Pytest and Selenium.

The framework follows best practices such as:

* Page Object Model (POM)
* Reusable fixtures
* Config-driven approach

---

## 🧰 Tech Stack

* Python
* Pytest
* Selenium
* YAML

---

## 📁 Project Structure

pytest-framework/
│
├── tests/
├── pages/
├── utils/
├── config/
├── conftest.py
├── pytest.ini
└── requirements.txt

---

## ⚙️ Features

* Fixtures for setup and teardown
* POM for better code structure
* Config file for test data
* HTML reporting

---
## 📌 Design Decisions
- Used Pytest fixtures for reusable setup and teardown
- Implemented Page Object Model (POM) for better maintainability
- Used config file to avoid hardcoding test data
## ▶️ How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run tests:

```bash
pytest
```

---

## 🧪 Sample Test

* Login functionality test
* Validates successful login

---

## 📊 Reporting

Execution report is generated in:

```
reports/report.html
```

---

## 🚀 Future Improvements

* Add Allure reporting
* Parallel execution
* CI/CD integration

---

## 👨‍💻 Author

Santosh Hiremath
