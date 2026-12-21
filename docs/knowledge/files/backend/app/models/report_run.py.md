---
type: Source File
title: backend/app/models/report_run.py
description: Defines the database model for a company research report run and its associated records.
resource: backend/app/models/report_run.py
tags:
- python
- database-models
role: Database models
language: python
lines: 62
symbols: 1
source_sha256: bfddab98a7849962ee17973859e9ab2942f4217653755cfdfdd62138e4ed5f6a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines the database model for a company research report run and its associated records.

# Functions and classes

### `ReportRun` — class · line 28

```
class ReportRun(Base)
```

Maps a report-run record with its user, company profile, report type, date and focus settings, status and timestamps, and relationships to its audit events, sources, evidence, facts, initiatives, sector drivers, versions, and feedback issues.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `uuid`, `datetime`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
