---
type: Source File
title: backend/app/models/refresh_token.py
description: Defines stored refresh tokens associated with user accounts.
resource: backend/app/models/refresh_token.py
tags:
- python
- database-models
role: Database models
language: python
lines: 42
symbols: 1
source_sha256: e23dca8815a7d92e2030de2372888e1c1eac10d0748a85e46d4f831adbe38727
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines stored refresh tokens associated with user accounts.

# Functions and classes

### `RefreshToken` — class · line 27

```
class RefreshToken(Base)
```

Maps refresh token rows with a user, unique token hash, expiry time, optional revocation time, and creation time, and relates each row to its User.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
