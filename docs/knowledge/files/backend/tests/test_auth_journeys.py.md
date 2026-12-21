---
type: Source File
title: backend/tests/test_auth_journeys.py
description: Tests end-to-end authentication journeys and security boundaries across signup, login, token refresh, logout, password reset, and protected report-run access.
resource: backend/tests/test_auth_journeys.py
tags:
- python
- tests
role: Tests
language: python
lines: 382
symbols: 14
source_sha256: ea5067a9ab06fb9402a6799ad4f7a0b1eef4eaaeb1d59a501b8b1899aa519e7d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Tests end-to-end authentication journeys and security boundaries across signup, login, token refresh, logout, password reset, and protected report-run access.

# Functions and classes

### `setup_db` — function · line 34

```
def setup_db()
```

Creates the database tables before each test and drops them afterward.

### `client` — function · line 41

```
def client()
```

Provides a FastAPI test client for sending requests to the application.

### `db` — function · line 46

```
def db()
```

Provides a SQLAlchemy session for querying test data and closes it after the test.

### `hash_token` — function · line 54

```
def hash_token(token: str) -> str
```

Returns the SHA-256 hex digest of a token string.

### `TestCompleteAuthJourney` — class · line 58

```
class TestCompleteAuthJourney
```

Groups end-to-end tests that exercise multiple authentication API steps.

#### `TestCompleteAuthJourney.test_complete_signup_to_login_journey` — method · line 61

```
def test_complete_signup_to_login_journey(self, client: TestClient, db: Session)
```

Signs up and logs in a user, then uses the access token to list that user's report runs.

#### `TestCompleteAuthJourney.test_complete_login_refresh_logout_journey` — method · line 100

```
def test_complete_login_refresh_logout_journey(self, client: TestClient, db: Session)
```

Signs up and logs in a user, refreshes the refresh token, logs out with the replacement token, and checks that reusing it is rejected.

#### `TestCompleteAuthJourney.test_complete_password_reset_journey` — method · line 148

```
def test_complete_password_reset_journey(self, client: TestClient, db: Session)
```

Exercises signup, password-reset request and confirmation, then checks that the user can log in with the new password.

#### `TestCompleteAuthJourney.test_password_reset_revokes_all_refresh_tokens` — method · line 200

```
def test_password_reset_revokes_all_refresh_tokens(self, client: TestClient, db: Session)
```

Checks that completing a password reset revokes the user's existing refresh tokens.

### `TestSecurityBoundaries` — class · line 244

```
class TestSecurityBoundaries
```

Groups tests for authentication and user-data security boundaries.

#### `TestSecurityBoundaries.test_cannot_access_other_users_data` — method · line 247

```
def test_cannot_access_other_users_data(self, client: TestClient, db: Session)
```

Checks that an authenticated user cannot access another user's data.

#### `TestSecurityBoundaries.test_expired_access_token_rejected` — method · line 301

```
def test_expired_access_token_rejected(self, client: TestClient, db: Session)
```

Checks that an expired access token cannot authorize a protected request.

#### `TestSecurityBoundaries.test_token_without_type_claim_rejected` — method · line 330

```
def test_token_without_type_claim_rejected(self, client: TestClient, db: Session)
```

Checks that a token without the expected token-type claim is rejected for authorization.

#### `TestSecurityBoundaries.test_password_reset_nonexistent_email_no_enumeration` — method · line 359

```
def test_password_reset_nonexistent_email_no_enumeration(self, client: TestClient)
```

Requests a password reset for an unregistered email and checks that the response does not reveal whether the email exists.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/password_reset_token.py](/files/backend/app/models/password_reset_token.py.md)
- [backend/app/models/refresh_token.py](/files/backend/app/models/refresh_token.py.md)
- [backend/app/models/report_run.py](/files/backend/app/models/report_run.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)

Libraries: `hashlib`, `datetime`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
