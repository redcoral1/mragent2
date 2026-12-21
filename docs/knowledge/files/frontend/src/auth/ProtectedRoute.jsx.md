---
type: Source File
title: frontend/src/auth/ProtectedRoute.jsx
description: Restricts access to child content until the user has an authenticated session.
resource: frontend/src/auth/ProtectedRoute.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 28
symbols: 1
source_sha256: 0e307c9c74cef36e7d0b59ec79b186f8caaeade99a80cfab7f612ae479ea2ba1
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Restricts access to child content until the user has an authenticated session.

# Functions and classes

### `ProtectedRoute` — React component · line 5

```
export default function ProtectedRoute({ children })
```

Takes child elements, attempts to restore an anonymous session, renders a session-checking message while checking, redirects unauthenticated users to /login with their location, and otherwise renders the children.

# Dependencies

Project files this file uses:

- [frontend/src/auth/AuthContext.jsx](/files/frontend/src/auth/AuthContext.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
