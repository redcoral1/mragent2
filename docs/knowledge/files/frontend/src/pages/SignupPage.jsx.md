---
type: Source File
title: frontend/src/pages/SignupPage.jsx
description: Renders the account-creation screen for users who want to submit and track private company research requests.
resource: frontend/src/pages/SignupPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 93
symbols: 3
source_sha256: 67220b6d07722d9a6628870de7df753736df73ecb91572f81796098349042a67
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Renders the account-creation screen for users who want to submit and track private company research requests.

# Functions and classes

### `SignupPage` — React component · line 5

```
export default function SignupPage()
```

Renders an email and password signup form with validation feedback and a link to sign in, and navigates to the login screen after successful signup.

### `handleChange` — function · line 12

```
const handleChange = (e) =>
```

Takes a form change event and updates the matching field in the signup form state.

### `handleSubmit` — function · line 20

```
const handleSubmit = async (e) =>
```

Takes a form submission event, validates the email and password, calls the signup API, and navigates to login or displays an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
