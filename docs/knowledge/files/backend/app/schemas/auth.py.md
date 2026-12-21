---
type: Source File
title: backend/app/schemas/auth.py
description: Defines Pydantic request and response schemas for signup, login, user data, tokens, and password resets.
resource: backend/app/schemas/auth.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 107
symbols: 9
source_sha256: 0c9a6189d55a66e558252608d6e620380bcfec453be1cc3177b2ada541b8af67
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines Pydantic request and response schemas for signup, login, user data, tokens, and password resets.

# Functions and classes

### `_agentic_lenient_value` — function · line 13

```
def _agentic_lenient_value(cls, name, value)
```

Takes a Pydantic model class, field name, and value, converts certain database value types to the field’s declared type when applicable, and otherwise returns the value unchanged.

### `SignupRequest` — class · line 60

```
class SignupRequest(BaseModel)
```

Defines signup input with an email of at most 320 characters and a password of 12–128 characters.

### `LoginRequest` — class · line 66

```
class LoginRequest(BaseModel)
```

Defines login input with an email of at most 320 characters and a password of 1–128 characters.

### `UserResponse` — class · line 72

```
class UserResponse(BaseModel)
```

Defines user output with optional ID, email, role, and creation timestamp fields, and applies lenient conversion to input field values.

#### `UserResponse._agentic_lenient` — method · line 82

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info, normalizes the value for the named UserResponse field, and returns it for validation.

### `TokenResponse` — class · line 86

```
class TokenResponse(BaseModel)
```

Defines token output with optional access token, bearer token type, and expiry duration fields, and applies lenient conversion to input field values.

#### `TokenResponse._agentic_lenient` — method · line 94

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info, normalizes the value for the named TokenResponse field, and returns it for validation.

### `PasswordResetRequest` — class · line 98

```
class PasswordResetRequest(BaseModel)
```

Defines password-reset request input containing an email of at most 320 characters.

### `PasswordResetConfirm` — class · line 103

```
class PasswordResetConfirm(BaseModel)
```

Defines password-reset confirmation input containing a 32–512-character token and a new password of 12–128 characters.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`, `uuid`

# Related

- [Architecture overview](/architecture.md)
