---
type: Source File
title: backend/app/models/audit_event.py
description: Defines the ORM record for audit events associated with a report run and optionally with a user.
resource: backend/app/models/audit_event.py
tags:
- python
- database-models
role: Database models
language: python
lines: 48
symbols: 1
source_sha256: ff616a77dde25cd68015ee3d85e28bf40a9dd5b53a9b41630275778102dd971a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines the ORM record for audit events associated with a report run and optionally with a user.

# Functions and classes

### `AuditEvent` — class · line 28

```
class AuditEvent(Base)
```

Maps audit-event rows to `companyresearch_report_audit_events`, including the report run, optional user, event type, JSON details, and creation time.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `uuid`, `datetime`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
