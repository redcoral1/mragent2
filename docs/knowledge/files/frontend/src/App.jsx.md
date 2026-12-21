---
type: Source File
title: frontend/src/App.jsx
description: Renders the MRAgent2 application shell and configures navigation and authentication-aware routes.
resource: frontend/src/App.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 90
symbols: 3
source_sha256: 002363628414d6b7fa70764a92f2408591a8c9dda7702a0d52af3aae3c1d404a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Renders the MRAgent2 application shell and configures navigation and authentication-aware routes.

- Screens (routes): `/`, `/login`, `/signup`, `/password-reset`, `/workspace`, `*`

# Functions and classes

### `AppHeader` — React component · line 9

```
function AppHeader()
```

AppHeader renders the MRAgent2 brand and navigation links, showing sign-in and account-creation links when unauthenticated or a sign-out button when authenticated.

### `handleSignOut` — function · line 13

```
const handleSignOut = async () =>
```

handleSignOut awaits the authentication context's signOut function and then navigates to /login with history replacement, even if sign-out fails.

### `App` — React component · line 66

```
export default function App()
```

App renders the application header and routes for login, signup, password reset, and the protected research workspace, redirecting the root to /workspace and unknown paths to the root.

# Dependencies

Project files this file uses:

- [frontend/src/auth/AuthContext.jsx](/files/frontend/src/auth/AuthContext.jsx.md)
- [frontend/src/auth/ProtectedRoute.jsx](/files/frontend/src/auth/ProtectedRoute.jsx.md)
- [frontend/src/pages/LoginPage.jsx](/files/frontend/src/pages/LoginPage.jsx.md)
- [frontend/src/pages/PasswordResetPage.jsx](/files/frontend/src/pages/PasswordResetPage.jsx.md)
- [frontend/src/pages/ResearchWorkspacePage.jsx](/files/frontend/src/pages/ResearchWorkspacePage.jsx.md)
- [frontend/src/pages/SignupPage.jsx](/files/frontend/src/pages/SignupPage.jsx.md)

Libraries: `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
