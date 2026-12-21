---
type: Source File
title: backend/tests/test_models.py
description: Tests that the SQLAlchemy model classes and their relationships are registered for the application's database tables.
resource: backend/tests/test_models.py
tags:
- python
- database-models
role: Database models
language: python
lines: 108
symbols: 15
source_sha256: 4ffb62c28da4e9a757b7621bc607579c6d718aaad500bb66d0f0ed0454aff777
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Tests that the SQLAlchemy model classes and their relationships are registered for the application's database tables.

# Functions and classes

### `TestAllModelsDeclared` — class · line 36

```
class TestAllModelsDeclared
```

Groups tests that verify the declared ORM models and their relationship configuration.

#### `TestAllModelsDeclared.test_all_model_relationships_configure` — method · line 39

```
def test_all_model_relationships_configure(self)
```

Takes no test data, configures SQLAlchemy mappers, and asserts that `SourceRecord` has `company_facts` and `evidence_items` relationships.

#### `TestAllModelsDeclared.test_user_model_declared` — method · line 44

```
def test_user_model_declared(self)
```

Takes no test data and asserts that `User` maps to `companyresearch_users`.

#### `TestAllModelsDeclared.test_refresh_token_model_declared` — method · line 49

```
def test_refresh_token_model_declared(self)
```

Takes no test data and asserts that `RefreshToken` maps to `companyresearch_refresh_tokens`.

#### `TestAllModelsDeclared.test_password_reset_token_model_declared` — method · line 54

```
def test_password_reset_token_model_declared(self)
```

Takes no test data and asserts that `PasswordResetToken` maps to `companyresearch_password_reset_tokens`.

#### `TestAllModelsDeclared.test_company_profile_model_declared` — method · line 59

```
def test_company_profile_model_declared(self)
```

Takes no test data and asserts that `CompanyProfile` maps to `companyresearch_company_profiles`.

#### `TestAllModelsDeclared.test_report_run_model_declared` — method · line 64

```
def test_report_run_model_declared(self)
```

Takes no test data and asserts that `ReportRun` maps to `companyresearch_report_runs`.

#### `TestAllModelsDeclared.test_audit_event_model_declared` — method · line 69

```
def test_audit_event_model_declared(self)
```

Takes no test data and asserts that `AuditEvent` maps to `companyresearch_report_audit_events`.

#### `TestAllModelsDeclared.test_source_record_model_declared` — method · line 74

```
def test_source_record_model_declared(self)
```

Takes no test data and asserts that `SourceRecord` maps to `companyresearch_source_records`.

#### `TestAllModelsDeclared.test_evidence_item_model_declared` — method · line 79

```
def test_evidence_item_model_declared(self)
```

Takes no test data and asserts that `EvidenceItem` maps to `companyresearch_evidence_items`.

#### `TestAllModelsDeclared.test_company_fact_model_declared` — method · line 84

```
def test_company_fact_model_declared(self)
```

Takes no test data and asserts that `CompanyFact` maps to `companyresearch_company_facts`.

#### `TestAllModelsDeclared.test_growth_initiative_model_declared` — method · line 89

```
def test_growth_initiative_model_declared(self)
```

Takes no test data and asserts that `GrowthInitiative` maps to `companyresearch_growth_initiatives`.

#### `TestAllModelsDeclared.test_sector_driver_model_declared` — method · line 94

```
def test_sector_driver_model_declared(self)
```

Takes no test data and asserts that `SectorDriver` maps to `companyresearch_sector_drivers`.

#### `TestAllModelsDeclared.test_report_version_model_declared` — method · line 99

```
def test_report_version_model_declared(self)
```

Takes no test data and asserts that `ReportVersion` maps to `companyresearch_report_versions`.

#### `TestAllModelsDeclared.test_feedback_issue_model_declared` — method · line 104

```
def test_feedback_issue_model_declared(self)
```

Takes no test data and asserts that `FeedbackIssue` maps to `companyresearch_feedback_issues`.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/audit_event.py](/files/backend/app/models/audit_event.py.md)
- [backend/app/models/company_fact.py](/files/backend/app/models/company_fact.py.md)
- [backend/app/models/company_profile.py](/files/backend/app/models/company_profile.py.md)
- [backend/app/models/evidence_item.py](/files/backend/app/models/evidence_item.py.md)
- [backend/app/models/feedback_issue.py](/files/backend/app/models/feedback_issue.py.md)
- [backend/app/models/growth_initiative.py](/files/backend/app/models/growth_initiative.py.md)
- [backend/app/models/password_reset_token.py](/files/backend/app/models/password_reset_token.py.md)
- [backend/app/models/refresh_token.py](/files/backend/app/models/refresh_token.py.md)
- [backend/app/models/report_run.py](/files/backend/app/models/report_run.py.md)
- [backend/app/models/report_version.py](/files/backend/app/models/report_version.py.md)
- [backend/app/models/sector_driver.py](/files/backend/app/models/sector_driver.py.md)
- [backend/app/models/source_record.py](/files/backend/app/models/source_record.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)

Libraries: `pytest`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
