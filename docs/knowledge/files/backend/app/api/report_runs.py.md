---
type: Source File
title: backend/app/api/report_runs.py
description: Defines authenticated API routes for listing, creating, retrieving, and cancelling a user's report runs.
resource: backend/app/api/report_runs.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 246
symbols: 4
source_sha256: ac68a226e0bb26983b1856f5019fe1414bab78c2cbd8659ffa879bbae0074b9e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines authenticated API routes for listing, creating, retrieving, and cancelling a user's report runs.

# Functions and classes

### `list_report_runs` — API endpoint · line 41

```
def list_report_runs(status_filter: Optional[str]=Query(None, alias='status'), limit: int=Query(20, ge=1, le=100), offset: int=Query(0, ge=0), db: Session=Depends(get_db), current_user=Depends(get_current_user))
```

Takes optional status, pagination values, a database session, and the current user, then returns that user's matching report runs with company details and a total count.

### `create_report_run` — API endpoint · line 90

```
def create_report_run(request: CreateReportRunRequest, db: Session=Depends(get_db), current_user=Depends(get_current_user))
```

Takes report-run details, a database session, and the current user, creates a company profile, queued report run, and audit event, then returns the new run with company details.

### `get_report_run` — API endpoint · line 151

```
def get_report_run(report_run_id: str, db: Session=Depends(get_db), current_user=Depends(get_current_user))
```

Takes a report-run ID, database session, and current user, then returns that user's matching report run with company details or a not-found error.

### `cancel_report_run` — API endpoint · line 193

```
def cancel_report_run(report_run_id: str, db: Session=Depends(get_db), current_user=Depends(get_current_user))
```

Takes a report-run ID, database session, and current user, then cancels the matching report run when permitted and returns its response.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/audit_event.py](/files/backend/app/models/audit_event.py.md)
- [backend/app/models/company_profile.py](/files/backend/app/models/company_profile.py.md)
- [backend/app/models/report_run.py](/files/backend/app/models/report_run.py.md)
- [backend/app/schemas/report_run.py](/files/backend/app/schemas/report_run.py.md)
- [backend/app/security.py](/files/backend/app/security.py.md)

Libraries: `uuid`, `datetime`, `typing`, `fastapi`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
