---
type: Source File
title: backend/app/models/feedback_issue.py
description: Defines user feedback issues recorded against report runs.
resource: backend/app/models/feedback_issue.py
tags:
- python
- database-models
role: Database models
language: python
lines: 50
symbols: 1
source_sha256: 821822225278fdd280437217f6e2c4507d7006df3093476ac8b14ddee89d8d45
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines user feedback issues recorded against report runs.

# Functions and classes

### `FeedbackIssue` — class · line 27

```
class FeedbackIssue(Base)
```

Maps feedback issue rows with a report run, optional user, issue type, description, optional section reference, status, optional resolution time, and creation time, and relates each row to its ReportRun and User.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
