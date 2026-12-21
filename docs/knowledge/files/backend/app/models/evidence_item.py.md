---
type: Source File
title: backend/app/models/evidence_item.py
description: Defines database records for evidence associated with a report run.
resource: backend/app/models/evidence_item.py
tags:
- python
- database-models
role: Database models
language: python
lines: 48
symbols: 1
source_sha256: c685dd30b172d280a50debecd389f7fd87a5b88369251cb7896a5cab43f89279
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines database records for evidence associated with a report run.

# Functions and classes

### `EvidenceItem` — class · line 27

```
class EvidenceItem(Base)
```

Maps evidence item rows with a report run, optional source record, evidence type, content, optional relevance score, and creation time, and relates each row to its ReportRun and SourceRecord.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
