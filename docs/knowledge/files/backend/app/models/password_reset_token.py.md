---
type: Source File
title: backend/app/models/password_reset_token.py
description: Defines stored password-reset tokens associated with user accounts.
resource: backend/app/models/password_reset_token.py
tags:
- python
- database-models
role: Database models
language: python
lines: 42
symbols: 1
source_sha256: f7740b978040e7839cf5fb9eff9804f8de12ade1b7885a60e3a42a3ac008f4d3
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines stored password-reset tokens associated with user accounts.

# Functions and classes

### `PasswordResetToken` — class · line 27

```
class PasswordResetToken(Base)
```

Maps password reset token rows with a user, unique token hash, expiry time, optional used time, and creation time, and relates each row to its User.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
