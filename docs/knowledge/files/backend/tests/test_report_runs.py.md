---
type: Source File
title: backend/tests/test_report_runs.py
description: Tests authenticated report-run creation, listing, retrieval, and cancellation through the report-runs API.
resource: backend/tests/test_report_runs.py
tags:
- python
- tests
role: Tests
language: python
lines: 369
symbols: 26
source_sha256: 5c2f658dd86ecaad8a7d527f0507ac0065e6443c2d9fa990ba1303684677561f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Tests authenticated report-run creation, listing, retrieval, and cancellation through the report-runs API.

# Functions and classes

### `setup_db` — function · line 28

```
def setup_db()
```

Creates the database tables before each test and drops them afterward.

### `client` — function · line 35

```
def client()
```

Provides a FastAPI test client for sending requests to the application.

### `db` — function · line 40

```
def db()
```

Provides a SQLAlchemy session for querying test data and closes it after the test.

### `auth_headers` — function · line 49

```
def auth_headers(client: TestClient)
```

Signs up and logs in a test user, then returns an Authorization header containing its bearer access token.

### `TestCreateReportRun` — class · line 69

```
class TestCreateReportRun
```

Groups tests for creating report runs through `/api/report-runs`.

#### `TestCreateReportRun.test_create_report_run_success` — method · line 70

```
def test_create_report_run_success(self, client: TestClient, auth_headers: dict)
```

Creates a report run with a company name and report type, then checks its queued response and default focus areas.

#### `TestCreateReportRun.test_create_report_run_with_all_fields` — method · line 89

```
def test_create_report_run_with_all_fields(self, client: TestClient, auth_headers: dict)
```

Creates a report run with company details, report options, and focus areas, then checks those values in the response.

#### `TestCreateReportRun.test_create_report_run_missing_company_name` — method · line 119

```
def test_create_report_run_missing_company_name(self, client: TestClient, auth_headers: dict)
```

Submits a report-run request without `company_name` and checks for HTTP 422.

#### `TestCreateReportRun.test_create_report_run_missing_report_type` — method · line 131

```
def test_create_report_run_missing_report_type(self, client: TestClient, auth_headers: dict)
```

Submits a report-run request without `report_type` and checks for HTTP 422.

#### `TestCreateReportRun.test_create_report_run_invalid_report_type` — method · line 143

```
def test_create_report_run_invalid_report_type(self, client: TestClient, auth_headers: dict)
```

Submits an unsupported `report_type` and checks for HTTP 422.

#### `TestCreateReportRun.test_create_report_run_unauthorized` — method · line 156

```
def test_create_report_run_unauthorized(self, client: TestClient)
```

Attempts to create a report run without authentication and checks for HTTP 401.

### `TestListReportRuns` — class · line 169

```
class TestListReportRuns
```

Groups tests for listing report runs through `/api/report-runs`.

#### `TestListReportRuns.test_list_report_runs_empty` — method · line 170

```
def test_list_report_runs_empty(self, client: TestClient, auth_headers: dict)
```

Lists report runs for an authenticated user with no runs and checks the empty result.

#### `TestListReportRuns.test_list_report_runs_with_data` — method · line 181

```
def test_list_report_runs_with_data(self, client: TestClient, auth_headers: dict)
```

Lists report runs after data has been created and checks the returned items.

#### `TestListReportRuns.test_list_report_runs_filter_by_status` — method · line 200

```
def test_list_report_runs_filter_by_status(self, client: TestClient, auth_headers: dict)
```

Lists report runs using a status filter and checks that the results match the requested status.

#### `TestListReportRuns.test_list_report_runs_pagination` — method · line 230

```
def test_list_report_runs_pagination(self, client: TestClient, auth_headers: dict)
```

Lists report runs with pagination parameters and checks the paginated response.

#### `TestListReportRuns.test_list_report_runs_unauthorized` — method · line 251

```
def test_list_report_runs_unauthorized(self, client: TestClient)
```

Attempts to list report runs without authentication and checks for HTTP 401.

### `TestGetReportRun` — class · line 257

```
class TestGetReportRun
```

Groups tests for retrieving an individual report run.

#### `TestGetReportRun.test_get_report_run_success` — method · line 258

```
def test_get_report_run_success(self, client: TestClient, auth_headers: dict)
```

Retrieves an existing report run by its ID and checks the successful response.

#### `TestGetReportRun.test_get_report_run_not_found` — method · line 277

```
def test_get_report_run_not_found(self, client: TestClient, auth_headers: dict)
```

Requests a report run ID that does not exist and checks the not-found response.

#### `TestGetReportRun.test_get_report_run_invalid_uuid` — method · line 287

```
def test_get_report_run_invalid_uuid(self, client: TestClient, auth_headers: dict)
```

Requests a report run using an invalid UUID and checks the error response.

### `TestCancelReportRun` — class · line 294

```
class TestCancelReportRun
```

Groups tests for cancelling report runs.

#### `TestCancelReportRun.test_cancel_report_run_success` — method · line 295

```
def test_cancel_report_run_success(self, client: TestClient, auth_headers: dict)
```

Cancels an existing report run and checks the successful response.

#### `TestCancelReportRun.test_cancel_already_cancelled_report_run` — method · line 315

```
def test_cancel_already_cancelled_report_run(self, client: TestClient, auth_headers: dict)
```

Attempts to cancel an already-cancelled report run and checks the response.

#### `TestCancelReportRun.test_cancel_report_run_not_found` — method · line 334

```
def test_cancel_report_run_not_found(self, client: TestClient, auth_headers: dict)
```

Attempts to cancel a report run ID that does not exist and checks the not-found response.

#### `TestCancelReportRun.test_cancel_creates_audit_event` — method · line 343

```
def test_cancel_creates_audit_event(self, client: TestClient, auth_headers: dict, db: Session)
```

Cancels a report run and checks that an audit event is recorded.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/report_run.py](/files/backend/app/models/report_run.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)

Libraries: `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
