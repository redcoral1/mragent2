---
type: Source File
title: backend/tests/test_auth.py
description: Tests the authentication API for signup, login, refresh-token rotation, password reset, and access-token authorization.
resource: backend/tests/test_auth.py
tags:
- python
- tests
role: Tests
language: python
lines: 523
symbols: 29
source_sha256: 4e0f88c2407a5924e7f1d075561a133e813a9a8939d4a65fa8b1960510fbb244
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Tests the authentication API for signup, login, refresh-token rotation, password reset, and access-token authorization.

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

### `TestSignup` — class · line 58

```
class TestSignup
```

Groups tests for the `/api/auth/signup` endpoint.

#### `TestSignup.test_signup_creates_user_with_bcrypt_hash` — method · line 59

```
def test_signup_creates_user_with_bcrypt_hash(self, client: TestClient, db: Session)
```

Posts a valid email and password to `/api/auth/signup` and checks for a created user whose stored password is a bcrypt hash.

#### `TestSignup.test_signup_response_no_plaintext_password` — method · line 81

```
def test_signup_response_no_plaintext_password(self, client: TestClient)
```

Posts signup details and checks that the response omits both the plaintext password and password hash.

#### `TestSignup.test_signup_duplicate_email_returns_409` — method · line 96

```
def test_signup_duplicate_email_returns_409(self, client: TestClient)
```

Submits signup requests with the same email and checks that the second receives HTTP 409.

#### `TestSignup.test_signup_invalid_email_returns_422` — method · line 117

```
def test_signup_invalid_email_returns_422(self, client: TestClient)
```

Submits an invalid email to `/api/auth/signup` and checks for HTTP 422.

#### `TestSignup.test_signup_short_password_returns_422` — method · line 129

```
def test_signup_short_password_returns_422(self, client: TestClient)
```

Submits a short password to `/api/auth/signup` and checks for HTTP 422.

### `TestLogin` — class · line 142

```
class TestLogin
```

Groups tests for the `/api/auth/login` endpoint.

#### `TestLogin.test_login_success_issues_jwt` — method · line 143

```
def test_login_success_issues_jwt(self, client: TestClient, db: Session)
```

Signs up and logs in a user, then checks that the response contains a bearer access token and configured expiry duration.

#### `TestLogin.test_login_sets_refresh_token_cookie` — method · line 167

```
def test_login_sets_refresh_token_cookie(self, client: TestClient)
```

Signs up and logs in a user, then checks the refresh-token cookie set by the response.

#### `TestLogin.test_login_invalid_credentials_rejected` — method · line 189

```
def test_login_invalid_credentials_rejected(self, client: TestClient)
```

Checks that login with an incorrect password is rejected.

#### `TestLogin.test_login_nonexistent_user_rejected` — method · line 210

```
def test_login_nonexistent_user_rejected(self, client: TestClient)
```

Checks that login for an email without a registered user is rejected.

### `TestRefreshToken` — class · line 223

```
class TestRefreshToken
```

Groups tests for refresh-token storage, rotation, reuse rejection, and logout.

#### `TestRefreshToken.test_login_stores_only_token_hash` — method · line 224

```
def test_login_stores_only_token_hash(self, client: TestClient, db: Session)
```

Logs in and checks that the refresh token stored in the database is hashed rather than stored as the raw cookie value.

#### `TestRefreshToken.test_refresh_rotates_token` — method · line 254

```
def test_refresh_rotates_token(self, client: TestClient, db: Session)
```

Uses a refresh token at `/api/auth/refresh` and checks that a replacement token is issued and the old token is rotated.

#### `TestRefreshToken.test_reuse_of_revoked_token_rejected` — method · line 292

```
def test_reuse_of_revoked_token_rejected(self, client: TestClient)
```

Attempts to refresh with a revoked token and checks that the request is rejected.

#### `TestRefreshToken.test_logout_revokes_refresh_token` — method · line 324

```
def test_logout_revokes_refresh_token(self, client: TestClient, db: Session)
```

Logs out using a refresh token and checks that the token is revoked.

### `TestPasswordReset` — class · line 359

```
class TestPasswordReset
```

Groups tests for password-reset requests and reset-token handling.

#### `TestPasswordReset.test_reset_request_same_response_for_existing_and_nonexistent` — method · line 360

```
def test_reset_request_same_response_for_existing_and_nonexistent(self, client: TestClient)
```

Requests password resets for registered and unregistered emails and checks that the responses are the same.

#### `TestPasswordReset.test_reset_token_stored_as_hash` — method · line 385

```
def test_reset_token_stored_as_hash(self, client: TestClient, db: Session)
```

Creates a password-reset token and checks that its database record stores a hash rather than the raw token.

#### `TestPasswordReset.test_reset_token_single_use` — method · line 410

```
def test_reset_token_single_use(self, client: TestClient, db: Session)
```

Uses a password-reset token and checks that it cannot be used a second time.

#### `TestPasswordReset.test_reset_token_expires` — method · line 446

```
def test_reset_token_expires(self, client: TestClient, db: Session)
```

Checks that an expired password-reset token cannot be used.

### `TestAuthorization` — class · line 481

```
class TestAuthorization
```

Groups tests for access control on a protected route.

#### `TestAuthorization.test_protected_route_without_token_returns_401` — method · line 482

```
def test_protected_route_without_token_returns_401(self, client: TestClient)
```

Requests a protected route without an access token and checks for HTTP 401.

#### `TestAuthorization.test_protected_route_with_invalid_token_returns_401` — method · line 488

```
def test_protected_route_with_invalid_token_returns_401(self, client: TestClient)
```

Requests a protected route with an invalid access token and checks for HTTP 401.

#### `TestAuthorization.test_protected_route_with_valid_token_succeeds` — method · line 497

```
def test_protected_route_with_valid_token_succeeds(self, client: TestClient)
```

Requests a protected route with a valid access token and checks that the request succeeds.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/password_reset_token.py](/files/backend/app/models/password_reset_token.py.md)
- [backend/app/models/refresh_token.py](/files/backend/app/models/refresh_token.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)

Libraries: `hashlib`, `datetime`, `unittest.mock`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
