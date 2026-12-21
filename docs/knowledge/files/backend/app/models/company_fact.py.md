---
type: Source File
title: backend/app/models/company_fact.py
description: Defines the ORM record for facts collected about a company during a report run.
resource: backend/app/models/company_fact.py
tags:
- python
- database-models
role: Database models
language: python
lines: 50
symbols: 1
source_sha256: 3f31e0a9f5e8994895ca40ca91ae0a569a48f74b2bb139ed1f0efa6b5ab73ab7
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines the ORM record for facts collected about a company during a report run.

# Functions and classes

### `CompanyFact` — class · line 27

```
class CompanyFact(Base)
```

Maps company-fact rows to `companyresearch_company_facts`, storing the fact type and value, optional unit, period, source record, and confidence alongside report-run relationships.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
