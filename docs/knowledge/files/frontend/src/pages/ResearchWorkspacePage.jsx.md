---
type: Source File
title: frontend/src/pages/ResearchWorkspacePage.jsx
description: Renders the authenticated research workspace for submitting requests, viewing and filtering report runs, and cancelling requests.
resource: frontend/src/pages/ResearchWorkspacePage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 120
symbols: 5
source_sha256: a3ba5c7067abee27b073136e4f6485af89d9331b6f042ddb8d42700a6fe74bcc
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Renders the authenticated research workspace for submitting requests, viewing and filtering report runs, and cancelling requests.

# Functions and classes

### `ResearchWorkspacePage` — React component · line 6

```
export default function ResearchWorkspacePage()
```

ResearchWorkspacePage loads and displays the user's report runs with a status filter and count, provides a new-request form, and shows loading, error, and cancellation states.

### `handleCreated` — function · line 35

```
const handleCreated = async () =>
```

handleCreated clears the status filter after a report run is created and reloads the list immediately if the filter was already empty.

### `handleCancel` — function · line 40

```
const handleCancel = async (reportRunId) =>
```

handleCancel accepts a report-run ID, calls the cancellation API, reloads the runs on success, and records an action error if cancellation fails.

### `handleFilterChange` — function · line 53

```
const handleFilterChange = (e) =>
```

handleFilterChange accepts the status select change event and stores its selected value as the report-run filter.

### `handleRetry` — function · line 57

```
const handleRetry = () =>
```

handleRetry reloads the report-run list after a load error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/ReportRunList.jsx](/files/frontend/src/components/ReportRunList.jsx.md)
- [frontend/src/components/ResearchRequestForm.jsx](/files/frontend/src/components/ResearchRequestForm.jsx.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
