---
type: Source File
title: frontend/src/auth/AuthContext.jsx
description: Provides application-wide authentication state and session sign-in, sign-out, and restoration actions.
resource: frontend/src/auth/AuthContext.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 75
symbols: 2
source_sha256: 01ce642df8d28ed0cae9da5b902cccd47e6815e8de73e1962fdbea9b1e46fb7c
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Provides application-wide authentication state and session sign-in, sign-out, and restoration actions.

# Functions and classes

### `AuthProvider` — React component · line 12

```
export function AuthProvider({ children })
```

Takes child elements and renders them inside an authentication context that exposes the access token, status, authentication flag, and session actions.

### `useAuth` — React hook · line 70

```
export function useAuth()
```

Takes no arguments and returns the current authentication context, throwing an error if called outside AuthProvider.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
