---
type: Source File
title: backend/app/models/sector_driver.py
description: Defines the database model for a sector driver identified during a report run.
resource: backend/app/models/sector_driver.py
tags:
- python
- database-models
role: Database models
language: python
lines: 44
symbols: 1
source_sha256: 276793277e389fe4729b75c7e19266fcf5c1d7d107d017bf95b5bd1dc27e8144
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines the database model for a sector driver identified during a report run.

# Functions and classes

### `SectorDriver` — class · line 27

```
class SectorDriver(Base)
```

Maps a sector-driver record linked to a report run, storing its name, optional type, description, impact assessment, company relevance, and creation time.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
