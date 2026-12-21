---
type: Source File
title: backend/app/models/growth_initiative.py
description: Defines growth initiatives associated with report runs.
resource: backend/app/models/growth_initiative.py
tags:
- python
- database-models
role: Database models
language: python
lines: 46
symbols: 1
source_sha256: 4df5101978f2c169b704475af64650fc329080767846cb6ef6edd072c7583671
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines growth initiatives associated with report runs.

# Functions and classes

### `GrowthInitiative` — class · line 27

```
class GrowthInitiative(Base)
```

Maps growth initiative rows with a report run, initiative name, optional description, strategic priority, expected impact, timeline, investment required, status, and creation time, and relates each row to its ReportRun.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
