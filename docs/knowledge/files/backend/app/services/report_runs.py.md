---
type: Source File
title: backend/app/services/report_runs.py
description: Creates, retrieves, lists, and cancels users’ company research report runs while recording audit events.
resource: backend/app/services/report_runs.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 157
symbols: 5
source_sha256: 518f5f59db2e5ae99be7aa767565b0d2394d4345203fa210dde04b9d02ca5b5f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Creates, retrieves, lists, and cancels users’ company research report runs while recording audit events.

# Functions and classes

### `create_company_profile` — function · line 33

```
def create_company_profile(db: Session, user_id: UUID, request: CreateReportRunRequest) -> CompanyProfile
```

Takes a database session, user ID, and report request, creates a company profile from the request fields, flushes it, and returns the profile.

### `create_report_run` — function · line 53

```
def create_report_run(db: Session, user_id: UUID, request: CreateReportRunRequest) -> ReportRun
```

Takes a database session, user ID, and report request, creates a company profile and queued report run with a creation audit event, commits the changes, and returns the refreshed run.

### `get_report_run` — function · line 95

```
def get_report_run(db: Session, report_run_id: UUID, user_id: UUID) -> Optional[ReportRun]
```

Takes a database session, report-run ID, and user ID, and returns that user’s matching report run or None.

### `list_report_runs` — function · line 103

```
def list_report_runs(db: Session, user_id: UUID, status: Optional[str]=None, limit: int=20, offset: int=0) -> tuple[list[ReportRun], int]
```

Takes a database session, user ID, optional status, limit, and offset, and returns the user’s matching runs ordered newest first together with the total count.

### `cancel_report_run` — function · line 123

```
def cancel_report_run(db: Session, report_run_id: UUID, user_id: UUID) -> Optional[ReportRun]
```

Takes a database session, report-run ID, and user ID, cancels the user’s matching queued run and records an audit event, or returns None if it is missing or not queued.

# Dependencies

Project files this file uses:

- [backend/app/models/audit_event.py](/files/backend/app/models/audit_event.py.md)
- [backend/app/models/company_profile.py](/files/backend/app/models/company_profile.py.md)
- [backend/app/models/report_run.py](/files/backend/app/models/report_run.py.md)
- [backend/app/schemas/report_run.py](/files/backend/app/schemas/report_run.py.md)

Libraries: `logging`, `datetime`, `typing`, `uuid`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
