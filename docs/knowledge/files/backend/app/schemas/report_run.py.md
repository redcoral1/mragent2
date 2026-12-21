---
type: Source File
title: backend/app/schemas/report_run.py
description: Defines Pydantic request and response schemas for company profiles and research report runs.
resource: backend/app/schemas/report_run.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 137
symbols: 9
source_sha256: a85b35b98d6e1ee83979bc5a0cdf48e0f7073f9e5b7ab60348bbaa552b435c53
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Defines Pydantic request and response schemas for company profiles and research report runs.

# Functions and classes

### `_agentic_lenient_value` — function · line 13

```
def _agentic_lenient_value(cls, name, value)
```

Converts a database value for a named model field to a compatible declared type when possible, returning the original value if no conversion applies or conversion fails.

### `CompanyProfileResponse` — class · line 60

```
class CompanyProfileResponse(BaseModel)
```

Defines the response fields for a company profile, including its UUID, company details, and reporting period.

#### `CompanyProfileResponse._agentic_lenient` — method · line 73

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and its validation information, then normalizes the value using _agentic_lenient_value before validating the company profile response.

### `CreateReportRunRequest` — class · line 77

```
class CreateReportRunRequest(BaseModel)
```

Defines and constrains the company details, report settings, optional date and time horizon, and focus areas accepted when creating a report run.

#### `CreateReportRunRequest.validate_focus_areas` — method · line 92

```
def validate_focus_areas(cls, v)
```

Takes the submitted focus_areas value, returns an empty list for null or the validated list of strings, and raises a validation error for other values or invalid items.

### `ReportRunResponse` — class · line 105

```
class ReportRunResponse(BaseModel)
```

Defines the response fields for a report run, including its company, report settings, status, progress stage, and timestamps.

#### `ReportRunResponse._agentic_lenient` — method · line 122

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and its validation information, then normalizes the value using _agentic_lenient_value before validating the report run response.

### `ReportRunListResponse` — class · line 126

```
class ReportRunListResponse(BaseModel)
```

Defines a paginated report-run response containing items, total count, limit, and offset.

#### `ReportRunListResponse._agentic_lenient` — method · line 135

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and its validation information, then normalizes the value using _agentic_lenient_value before validating the report-run list response.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`, `uuid`

# Related

- [Architecture overview](/architecture.md)
