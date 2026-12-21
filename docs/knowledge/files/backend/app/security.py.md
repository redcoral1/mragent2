---
type: Source File
title: backend/app/security.py
description: 'Python module: `get_current_user`, `require_role`.'
resource: backend/app/security.py
tags:
- python
- python-module
role: Python module
language: python
lines: 78
symbols: 2
source_sha256: 97bf275290c8a030c9938782798206f52fece9470eb1d851c8a75ae722fcb780
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Python module: `get_current_user`, `require_role`.

# Functions and classes

### `get_current_user` — function · line 31

```
def get_current_user(credentials: HTTPAuthorizationCredentials=Depends(security), db: Session=Depends(get_db)) -> User
```

Extract and validate the current user from the Bearer token.

### `require_role` — function · line 67

```
def require_role(roles: list[str])
```

Dependency that checks if the current user has one of the required roles.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)

Libraries: `typing`, `fastapi`, `fastapi.security`, `jose`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
