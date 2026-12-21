---
type: Source File
title: frontend/src/services/api.js
description: Provides the frontend API client for authentication, password reset, and report-run operations, including bearer-token refresh handling.
resource: frontend/src/services/api.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 163
symbols: 20
source_sha256: eb8d8a32b0e04b613afab0d8ee4974b4ed7369eb3c8216958a4c20d81b512152
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Provides the frontend API client for authentication, password reset, and report-run operations, including bearer-token refresh handling.

# Functions and classes

### `ApiError` — class · line 7

```
class ApiError extends Error
```

ApiError represents an API failure with a message, HTTP status, and server-provided detail.

#### `ApiError.constructor` — method · line 8

```
constructor(message, status, detail)
```

ApiError.constructor accepts a message, status, and detail, and stores them on the Error instance with the name ApiError.

### `setAccessToken` — function · line 16

```
export function setAccessToken(token)
```

setAccessToken stores the supplied access token or clears the stored token when given a falsey value.

### `setUnauthorizedHandler` — function · line 20

```
export function setUnauthorizedHandler(handler)
```

setUnauthorizedHandler stores the supplied function as the unauthorized callback, or clears it if the argument is not a function.

### `errorMessage` — function · line 24

```
function errorMessage(detail, fallback)
```

errorMessage accepts an API detail and fallback string, returning a detail string, joined validation messages, or the fallback.

### `readResponse` — function · line 32

```
async function readResponse(response)
```

readResponse accepts a fetch Response, returns null for status 204, parses successful JSON, or throws ApiError for a failed response.

### `send` — function · line 54

```
async function send(path, options = {}, includeAuth = false)
```

send accepts an API path, fetch options, and an authentication flag, sends a credentialed request to /api with JSON and an optional bearer token, and parses the response.

### `refreshAccessToken` — function · line 71

```
async function refreshAccessToken()
```

refreshAccessToken posts to /auth/refresh while sharing an in-progress refresh, stores the returned access token, and returns it or throws ApiError if none is available.

### `request` — function · line 86

```
async function request(path, options = {}, includeAuth = false, mayRefresh = true)
```

request accepts a path, options, an authentication flag, and a refresh flag; it sends the request, retries an authenticated 401 once after token refresh, and invokes the unauthorized handler if refresh fails.

### `jsonBody` — function · line 106

```
function jsonBody(value)
```

jsonBody accepts a value and returns its JSON string representation.

### `signup` — function · line 110

```
export async function signup(payload)
```

signup posts the supplied account payload to /auth/signup and returns the parsed response.

### `login` — function · line 114

```
export async function login(payload)
```

login posts the supplied credentials to /auth/login, stores the returned access token, and returns the login response.

### `refreshSession` — function · line 120

```
export async function refreshSession()
```

refreshSession refreshes the access token and returns the refreshed token.

### `logout` — function · line 124

```
export async function logout()
```

logout posts to /auth/logout and clears the stored access token whether the request succeeds or fails.

### `requestPasswordReset` — function · line 132

```
export async function requestPasswordReset(payload)
```

requestPasswordReset posts the supplied email payload to /auth/password-reset/request and returns the parsed response.

### `confirmPasswordReset` — function · line 136

```
export async function confirmPasswordReset(payload)
```

confirmPasswordReset posts the supplied token and new-password payload to /auth/password-reset/confirm and returns the parsed response.

### `getReportRuns` — function · line 140

```
export async function getReportRuns({ status, limit = 20, offset = 0 } = {})
```

getReportRuns requests /report-runs with optional status and limit and offset query parameters, using bearer authentication.

### `createReportRun` — function · line 148

```
export async function createReportRun(payload)
```

createReportRun posts the supplied research request payload to /report-runs using bearer authentication.

### `getReportRun` — function · line 152

```
export async function getReportRun(reportRunId)
```

getReportRun fetches /report-runs/{reportRunId}, URL-encoding the ID and using bearer authentication.

### `cancelReportRun` — function · line 156

```
export async function cancelReportRun(reportRunId)
```

cancelReportRun posts to /report-runs/{reportRunId}/cancel, URL-encoding the ID and using bearer authentication.

# Related

- [Architecture overview](/architecture.md)
