---
type: Source File
title: frontend/src/pages/PasswordResetPage.jsx
description: Renders account-recovery forms for requesting password-reset instructions and confirming a reset with a token and new password.
resource: frontend/src/pages/PasswordResetPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 141
symbols: 5
source_sha256: 3f31d6c6bf639b91c704b1dc734639561a20dbb7ebc62818749f4923bf6ec1d4
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Renders account-recovery forms for requesting password-reset instructions and confirming a reset with a token and new password.

# Functions and classes

### `PasswordResetPage` — React component · line 5

```
export default function PasswordResetPage()
```

PasswordResetPage renders the email reset-request form and the reset-token/new-password confirmation form, with separate loading, error, and success states.

### `handleRequestChange` — function · line 11

```
const handleRequestChange = (e) =>
```

handleRequestChange accepts an input change event, updates the matching request-data field, and clears the request form's loading, error, and success state.

### `handleConfirmChange` — function · line 20

```
const handleConfirmChange = (e) =>
```

handleConfirmChange accepts an input change event, updates the matching confirmation-data field, and clears the confirmation form's loading, error, and success state.

### `handleRequestSubmit` — function · line 29

```
const handleRequestSubmit = async (e) =>
```

handleRequestSubmit prevents the form's default submission, requests a password reset using the trimmed email, and updates the request form with the returned message or an error.

### `handleConfirmSubmit` — function · line 40

```
const handleConfirmSubmit = async (e) =>
```

handleConfirmSubmit prevents the form's default submission, confirms the reset using the trimmed token and entered new password, updates the confirmation status, and clears the fields after success.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
