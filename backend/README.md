# Backend API Exception Handling Practice

This workspace contains 50 small backend scenarios. They cover request validation, authentication, authorization, HTTP responses, calls to external services, database operations, file uploads, webhooks, and background jobs.

Each example follows the same classroom layout:

- Business purpose and error explanation
- Example input
- A `try` block with one failing operation
- A specific `except` block with an HTTP response code and a correction
- `else`, `finally`, and expected output

## Run an example

Open this folder in VS Code. Create and activate a virtual environment, then install Requests and SQLAlchemy for the external-service and database examples:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Then run one file:

```powershell
python .\01_customer_not_found_404.py
```

The examples use `HTTPStatus` so they run directly without starting a web server. For an optional FastAPI integration, install FastAPI separately. In a FastAPI route, translate the same Python exception into an HTTP response with `HTTPException`, for example:

```python
from fastapi import HTTPException

try:
    customer = customers[customer_id]
except KeyError as error:
    raise HTTPException(status_code=404, detail="Customer not found") from error
```

The `requests` examples model failures from services the backend calls. The SQLAlchemy examples use a temporary in-memory SQLite database, so they do not need a separate database server.
