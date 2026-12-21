---
type: Source File
title: frontend/src/pages/LoginPage.jsx
description: Renders the sign-in screen for users accessing their private company research workspace.
resource: frontend/src/pages/LoginPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 89
symbols: 3
source_sha256: 1a0e35cd76f62dc256ae00a14bc47f2fd6eec324f760fa6a3d61210f743f4c4e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Renders the sign-in screen for users accessing their private company research workspace.

# Functions and classes

### `LoginPage` — React component · line 5

```
export default function LoginPage()
```

Renders an email and password sign-in form, account-help links, and submission or error feedback, and navigates to the workspace after successful login.

### `handleChange` — function · line 11

```
const handleChange = (e) =>
```

Takes a form change event, updates the matching field in the login form state, and clears the current error message.

### `handleSubmit` — function · line 20

```
const handleSubmit = async (e) =>
```

Takes a form submission event, calls the login API with the trimmed email and password, then navigates to the workspace or displays an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
