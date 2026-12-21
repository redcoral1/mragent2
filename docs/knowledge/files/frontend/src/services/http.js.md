---
type: Source File
title: frontend/src/services/http.js
description: Provides a shared fetch-based HTTP client that prefixes API paths, serializes query parameters and JSON bodies, and converts failed responses into readable errors.
resource: frontend/src/services/http.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 101
symbols: 5
source_sha256: e2375ca5cd03edbeabc9b26e35687495370858f2c3e96af2c6b500c60865c160
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Provides a shared fetch-based HTTP client that prefixes API paths, serializes query parameters and JSON bodies, and converts failed responses into readable errors.

# Functions and classes

### `toQuery` — function · line 9

```
function toQuery(params)
```

toQuery accepts a parameters object and returns a URL query string, repeating array values and omitting null, undefined, and empty-string values.

### `withBase` — function · line 21

```
function withBase(path)
```

withBase accepts a path and returns it unchanged if absolute or already under /api, otherwise prefixing it with /api.

### `messageFrom` — function · line 29

```
function messageFrom(data, status)
```

messageFrom accepts response data and an HTTP status and returns a readable error message from detail, message, or error fields, including validation locations when present.

### `readBody` — function · line 46

```
async function readBody(response)
```

readBody accepts a fetch Response and returns null for status 204 or an empty or unreadable body, otherwise returning parsed JSON or the response text.

### `request` — function · line 67

```
export async function request(path, options = {})
```

request accepts a path and options for method, query parameters, body, headers, and abort signal, sends the request, returns parsed response data, or throws an Error containing the status and response data on failure.

# Related

- [Architecture overview](/architecture.md)
