---
type: Source File
title: backend/app/services/password_reset.py
description: Provides functions for generating, storing, validating, and consuming password-reset tokens.
resource: backend/app/services/password_reset.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 88
symbols: 5
source_sha256: 7130ff67ac0b7032382167b2ee43f593858d88f77b0cf4e504f8375369147f03
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Provides functions for generating, storing, validating, and consuming password-reset tokens.

# Functions and classes

### `generate_reset_token` — function · line 29

```
def generate_reset_token() -> str
```

Takes no inputs and returns a cryptographically secure URL-safe random reset token.

### `hash_token` — function · line 34

```
def hash_token(token: str) -> str
```

Takes a raw token string and returns its SHA-256 hexadecimal digest.

### `create_password_reset_token` — function · line 39

```
def create_password_reset_token(db: Session, user: User) -> str
```

Takes a database session and user, stores a hashed reset token with an expiry based on settings, and returns the raw token.

### `validate_reset_token` — function · line 57

```
def validate_reset_token(db: Session, raw_token: str) -> Optional[User]
```

Takes a database session and raw token, and returns the associated user if the token is unused and unexpired or None otherwise.

### `consume_reset_token` — function · line 73

```
def consume_reset_token(db: Session, raw_token: str) -> bool
```

Takes a database session and raw token, marks a matching unused token as used and returns True, or returns False if no unused token matches.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/models/password_reset_token.py](/files/backend/app/models/password_reset_token.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)

Libraries: `hashlib`, `secrets`, `datetime`, `typing`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
