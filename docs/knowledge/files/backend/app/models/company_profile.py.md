---
type: Source File
title: backend/app/models/company_profile.py
description: Defines the database model for a user's saved company profile used by report runs.
resource: backend/app/models/company_profile.py
tags:
- python
- database-models
role: Database models
language: python
lines: 46
symbols: 1
source_sha256: 7e4adbda31f7bbf43d67ece6be49b188a707b820dcd22ad2b5d84a6a14a205f7
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines the database model for a user's saved company profile used by report runs.

# Functions and classes

### `CompanyProfile` — class · line 27

```
class CompanyProfile(Base)
```

Maps company profile rows with an owner, company name, optional ticker, country, website, sector, and reporting period, plus creation time, and relates each profile to its User and ReportRun records.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
