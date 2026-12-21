---
type: Source File
title: backend/app/models/user.py
description: Defines the database model for an application user and the user's related records.
resource: backend/app/models/user.py
tags:
- python
- database-models
role: Database models
language: python
lines: 42
symbols: 1
source_sha256: 0794229a3821cd982903fec8e1c67fa29caa989aa98c9f069b419d0b92f91461
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines the database model for an application user and the user's related records.

# Functions and classes

### `User` — class · line 27

```
class User(Base)
```

Maps a user record with a unique email, password hash, role, and timestamps, and relates it to the user's refresh tokens, password-reset tokens, company profiles, report runs, and feedback issues.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
