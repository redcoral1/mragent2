---
type: Source File
title: backend/app/models/source_record.py
description: Defines the database model for source material collected during a report run.
resource: backend/app/models/source_record.py
tags:
- python
- database-models
role: Database models
language: python
lines: 47
symbols: 1
source_sha256: 1d8b40b359d3d9859b50976a177980da30128fe642cee72c68cd20ec4317eeab
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines the database model for source material collected during a report run.

# Functions and classes

### `SourceRecord` — class · line 27

```
class SourceRecord(Base)
```

Maps a source record linked to a report run, storing its type, optional URL, title, retrieval time, content hash, raw content, and links to related company facts and evidence items.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
