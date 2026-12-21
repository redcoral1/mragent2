---
type: Source File
title: backend/app/api/auth.py
description: Defines the authentication API routes for account signup, login, refresh-token rotation, logout, and password resets.
resource: backend/app/api/auth.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 182
symbols: 10
source_sha256: 3c9457daffad37edcc0889e2f49a862b8de44c49820b7692e003b91485ffbf2a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines the authentication API routes for account signup, login, refresh-token rotation, logout, and password resets.

# Functions and classes

### `_hash_token` — function · line 52

```
def _hash_token(token: str) -> str
```

Takes a raw token string and returns its SHA-256 hexadecimal digest for storage or lookup.

### `_create_access_token` — function · line 56

```
def _create_access_token(user_id: str, role: str) -> str
```

Takes a user ID and role and returns a signed JWT access token with an expiration and access-token type claim.

### `_create_refresh_token` — function · line 62

```
def _create_refresh_token() -> str
```

Takes no arguments and returns a cryptographically random URL-safe refresh token.

### `_set_refresh_cookie` — function · line 66

```
def _set_refresh_cookie(response: Response, token: str, max_age: int)
```

Takes an HTTP response, refresh token, and maximum age in seconds, then sets the `refresh_token` HTTP-only cookie.

### `signup` — API endpoint · line 79

```
def signup(request: SignupRequest, db: Session=Depends(get_db))
```

Takes signup details and a database session, creates a user with a bcrypt-hashed password, and returns the user response or a conflict error for an existing email.

### `login` — API endpoint · line 92

```
def login(request: LoginRequest, response: Response, db: Session=Depends(get_db))
```

Takes login details, an HTTP response, and a database session, verifies credentials, stores a hashed refresh token, sets its cookie, and returns an access-token response.

### `refresh_token` — API endpoint · line 108

```
def refresh_token(request: Request, response: Response, db: Session=Depends(get_db))
```

Takes the request, response, and database session, validates and rotates the refresh token from the cookie, then returns a new access-token response.

### `logout` — API endpoint · line 136

```
def logout(request: Request, response: Response, db: Session=Depends(get_db))
```

Takes the request and database session, ends the refresh-token session and clears the refresh-token cookie, returning the route's no-content response.

### `request_password_reset` — API endpoint · line 151

```
def request_password_reset(request: PasswordResetRequest, db: Session=Depends(get_db))
```

Takes a password-reset request and database session, starts the password-reset flow for the supplied account details, and returns the route response.

### `confirm_password_reset` — API endpoint · line 164

```
def confirm_password_reset(request: PasswordResetConfirm, db: Session=Depends(get_db))
```

Takes password-reset confirmation details and a database session, validates the reset token and updates the account password, returning the route response.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/password_reset_token.py](/files/backend/app/models/password_reset_token.py.md)
- [backend/app/models/refresh_token.py](/files/backend/app/models/refresh_token.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/schemas/auth.py](/files/backend/app/schemas/auth.py.md)

Libraries: `hashlib`, `secrets`, `datetime`, `typing`, `fastapi`, `jose`, `passlib.context`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
