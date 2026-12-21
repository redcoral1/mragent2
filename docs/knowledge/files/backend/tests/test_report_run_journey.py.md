---
type: Source File
title: backend/tests/test_report_run_journey.py
description: 'Tests: `setup_db`, `client`, `db`, `TestReportRunJourney`.'
resource: backend/tests/test_report_run_journey.py
tags:
- python
- tests
role: Tests
language: python
lines: 382
symbols: 11
source_sha256: f1c466ef73fe7ec10b7f4ef3a92328edbde99f14cbee8012460f429bd95031ab
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Tests: `setup_db`, `client`, `db`, `TestReportRunJourney`.

# Functions and classes

### `setup_db` — function · line 28

```
def setup_db()
```

Sets up db.

### `client` — function · line 35

```
def client()
```

Handles client.

### `db` — function · line 40

```
def db()
```

Handles db.

### `TestReportRunJourney` — class · line 48

```
class TestReportRunJourney
```

Test complete report run journeys from creation to cancellation.

#### `TestReportRunJourney.test_complete_report_run_lifecycle` — method · line 51

```
def test_complete_report_run_lifecycle(self, client: TestClient, db: Session)
```

Test the complete journey: create -> list -> get -> cancel.

#### `TestReportRunJourney.test_multiple_report_runs_with_filtering` — method · line 127

```
def test_multiple_report_runs_with_filtering(self, client: TestClient, db: Session)
```

Test creating multiple report runs and filtering by status.

#### `TestReportRunJourney.test_report_run_validation_errors` — method · line 177

```
def test_report_run_validation_errors(self, client: TestClient)
```

Test validation errors for report run creation.

#### `TestReportRunJourney.test_cancel_non_cancellable_report_run` — method · line 226

```
def test_cancel_non_cancellable_report_run(self, client: TestClient, db: Session)
```

Test that cancelling an already cancelled report run returns 409.

#### `TestReportRunJourney.test_get_nonexistent_report_run` — method · line 263

```
def test_get_nonexistent_report_run(self, client: TestClient)
```

Test that getting a nonexistent report run returns 404.

#### `TestReportRunJourney.test_report_run_with_minimal_fields` — method · line 290

```
def test_report_run_with_minimal_fields(self, client: TestClient)
```

Test creating a report run with only required fields.

#### `TestReportRunJourney.test_pagination_of_report_runs` — method · line 329

```
def test_pagination_of_report_runs(self, client: TestClient)
```

Test pagination of report run listing.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/report_run.py](/files/backend/app/models/report_run.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)

Libraries: `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
