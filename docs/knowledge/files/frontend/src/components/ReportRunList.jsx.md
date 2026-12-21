---
type: Source File
title: frontend/src/components/ReportRunList.jsx
description: Displays research requests as loading, error, empty, or tabular list states with cancellation controls for queued runs.
resource: frontend/src/components/ReportRunList.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 89
symbols: 3
source_sha256: 87098c9ad8a6a8c7a802d597ea9c0547b65c02402fe0822515c9fafae0324a4a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Displays research requests as loading, error, empty, or tabular list states with cancellation controls for queued runs.

# Functions and classes

### `displayDate` — function · line 1

```
function displayDate(value)
```

Takes a date value and returns its localized medium-date string, or an em dash if the value is absent or invalid.

### `reportTypeLabel` — function · line 8

```
function reportTypeLabel(reportType)
```

Takes a report type and returns “Executive brief” for executive_brief or “Full report” otherwise.

### `ReportRunList` — React component · line 12

```
export default function ReportRunList({ runs = [], loading = false, error = "", onCancel, cancellingId = null, })
```

Takes runs, loading and error state, and optional cancellation props, then renders the corresponding state message or a table of company, report type, status, submission date, and queued-run cancel actions.

# Related

- [Architecture overview](/architecture.md)
