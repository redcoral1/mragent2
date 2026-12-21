---
type: Source File
title: frontend/src/components/ResearchRequestForm.jsx
description: Renders a form for entering company and report details and submitting a research request.
resource: frontend/src/components/ResearchRequestForm.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 197
symbols: 4
source_sha256: 7ce9b7629490008f599819bca3cd8074b98ff23585ea99bc377a1e604e3e76b9
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Renders a form for entering company and report details and submitting a research request.

# Functions and classes

### `optionalValue` — function · line 17

```
function optionalValue(value)
```

Takes a string, trims surrounding whitespace, and returns the trimmed value or undefined when it is blank.

### `ResearchRequestForm` — React component · line 22

```
export default function ResearchRequestForm({ onCreated })
```

Renders a research-request form and accepts an optional onCreated callback to run after a report run is created.

### `handleChange` — function · line 29

```
const handleChange = (e) =>
```

Takes a form change event, updates the matching field in form state, and clears the displayed validation, request, and success messages.

### `handleSubmit` — function · line 40

```
const handleSubmit = async (e) =>
```

Takes a form submit event, validates the company name, website, and focus areas, submits the assembled payload through createReportRun, and updates the form messages and optional onCreated callback based on the result.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
