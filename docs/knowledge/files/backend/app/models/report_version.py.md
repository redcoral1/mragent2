---
type: Source File
title: backend/app/models/report_version.py
description: Defines the database model for a generated version of a report run.
resource: backend/app/models/report_version.py
tags:
- python
- database-models
role: Database models
language: python
lines: 43
symbols: 1
source_sha256: a0f850f543fdf4f3faf95783244d3721a9e8af80c9f173a283dbde6c4ded48d4
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines the database model for a generated version of a report run.

# Functions and classes

### `ReportVersion` — class · line 27

```
class ReportVersion(Base)
```

Maps a report-version record containing its report run, version number, report content, generation and creation timestamps, and optional format.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
