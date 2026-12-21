---
type: Source File
title: backend/app/database.py
description: Configures the SQLAlchemy database engine and session dependency, including PostgreSQL schema selection.
resource: backend/app/database.py
tags:
- python
- database-connection
role: Database connection
language: python
lines: 68
symbols: 2
source_sha256: 84ba89701dd91524ddcb56ed018fe26e8d43eddc14ab00c14b3397aad51b7401
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Configures the SQLAlchemy database engine and session dependency, including PostgreSQL schema selection.

# Functions and classes

### `Base` — class · line 23

```
class Base(DeclarativeBase)
```

Base is the SQLAlchemy declarative base used to define application ORM models.

### `get_db` — function · line 34

```
def get_db()
```

get_db creates a SessionLocal database session, yields it to the caller, and closes it when the caller is done.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)
- [backend/app/agentic_db_schema.py](/files/backend/app/agentic_db_schema.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
