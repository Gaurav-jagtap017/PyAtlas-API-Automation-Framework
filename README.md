🚀 PyAtlas API Automation Framework (Python + Pytest)

A scalable, maintainable, and production-grade API Automation Suite built using Python, Pytest, and Requests.
Designed for real-world SDET use cases with parallel execution, idempotent tests, schema validation, dynamic test data, and rich HTML reports.

📌 Key Features

✅ 1. Modular API Automation Framework

Clean folder structure

Reusable utility modules

Configurable clients & fixtures

Project follows industry SDET standards for maintainability


✅ 2. Fully Idempotent Test Cases

Every test is self-contained

No shared state between tests

Uses UUID-based dynamic email generation to avoid duplicates


✅ 3. Parallel Execution (Pytest-xdist)

Run test suites on multiple CPUs using:

pytest -n auto

Fixtures designed to be thread-safe

Each test creates its own data → no collision


✅ 4. Schema Validation Support

JSON schema validation implemented under schema_data/

Ensures response contract correctness


✅ 5. Logging System

Centralized logging with rotation

Logs stored under /logs/pytest.log

All API requests + responses logged for debugging


✅ 6. HTML Reporting

Pytest-HTML integrated

Reports generated at:

/reports
├── ParallelExecution.html
└── regression.html


✅ 7. Dummy Data Management

All test data handled dynamically

No static data dependency

Safe for parallel & repeated executions


🔜 Upcoming Enhancements

Feature	Status

Dockerized Test Runner	⏳ In Progress
GitHub Actions CI/CD Integration	⏳ Planned
Test Dashboard + Email Reports	🔜 Future Release


📁 Project Structure

API-Automation/
│── logs/
│   └── pytest.log
│
│── reports/
│   ├── assets
│   ├── ParallelExecution.html
│   ├── ParallelExecution2.html
│   └── regression.html
│
│── schema_data/
│   └── schema_details.py
│
│── tests/
│   ├── __init__.py
│   └── test_crud.py
│
│── utils/
│   ├── __init__.py
│   ├── api_client.py
│   └── logger.py
│
│── .gitignore
│── conftest.py
│── pytest.ini
│── requirements.txt
│── README.md
└── venv/



🛠️ Tech Stack

Component	Technology

Language	Python 3.x
Test Runner	Pytest
API Client	Requests
Parallel Execution	Pytest-xdist
Reporting	Pytest-HTML
Schema Validation	jsonschema
Logging	Python logging module



⚙️ Setup Instructions

📥 Clone the repository

git clone https://github.com/Gaurav-jagtap017/PyAtlas-API-Automation-Framework.git
cd <repo-name>

📦 Create Virtual Environment

python -m venv venv
source venv/bin/activate   # mac/linux
venv\Scripts\activate      # windows

📚 Install Dependencies

pip install -r requirements.txt



▶️ How to Run Tests

🧪 Run full suite

pytest

⚡ Run tests in parallel

pytest -n auto

📊 Generate HTML Report

pytest --html=reports/regression.html --self-contained-html



📂 Sample Test (CRUD Flow)

def test_post_valid_login(create_user):
    valid_user = create_user["user_email_password"]
    response = api_client.post("/verifyLogin", json=valid_user)

    assert response.status_code == 200
    assert response.json()["message"] == "User exists!"



🧪 Idempotency Strategy

To prevent 409/duplicate-user failures:

Email generated using:

uuid.uuid4().hex[:6]

Each test run → new user

Avoids test interference

Enables safe parallel execution



📝 Best Practices Followed

✔ Clean separation of test logic, test data & utilities
✔ Page Object equivalent modular design for APIs
✔ Fail-safe fixtures with setup/teardown
✔ Flat & readable test naming conventions
✔ Logging at request + response level
✔ Production-level exception handling
✔ Reusable client wrapper


🤝 Contributing

PRs and feedback are welcome.
Future enhancements (Docker + CI/CD) will be added to the roadmap.


📧 Contact

Gaurav Jagtap
SDET / Automation Engineer
📍 India
📩 gaurav.jagtap546@gmail.com
LinkedIn: https://www.linkedin.com/in/gaurav-jagtap-4b429716b
