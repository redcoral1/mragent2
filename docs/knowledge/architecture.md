---
type: Architecture
title: MRAgent2 architecture
description: Stack, components, API, data model, screens and file map of MRAgent2.
tags:
- architecture
- overview
stack:
- FastAPI
- SQLAlchemy
- Pydantic
- pandas
- React
- Vite
- axios
- React Router
- Recharts
- Docker
- PostgreSQL
files_documented: 68
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-21T12:35:04Z'
status: stable
---

# Overview

MRAgent2 has 68 documented source files built with FastAPI, SQLAlchemy, Pydantic, pandas, React, Vite, axios, React Router, Recharts, Docker, PostgreSQL.

Start here, then open a file's doc for every function in it. Each doc links back to its source path; read the source only when the doc is not enough.

# Components

| Part | Files | Entry points |
|------|-------|--------------|
| `(repository root)` | 1 | - |
| `backend` | 42 | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| `frontend` | 25 | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md), [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) |

# API endpoints

| Method | Path | File |
|--------|------|------|
| GET | `/` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| POST | `/api/auth/login` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/logout` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/confirm` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/request` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/refresh` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/signup` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| GET | `/api/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/api/report-runs` | [`backend/app/api/report_runs.py`](/files/backend/app/api/report_runs.py.md) |
| POST | `/api/report-runs` | [`backend/app/api/report_runs.py`](/files/backend/app/api/report_runs.py.md) |
| GET | `/api/report-runs/{report_run_id}` | [`backend/app/api/report_runs.py`](/files/backend/app/api/report_runs.py.md) |
| POST | `/api/report-runs/{report_run_id}/cancel` | [`backend/app/api/report_runs.py`](/files/backend/app/api/report_runs.py.md) |
| GET | `/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/{full_path:path}` | [`backend/app/main.py`](/files/backend/app/main.py.md) |

# Data model

| Table | Model | Columns | File |
|-------|-------|---------|------|
| `companyresearch_company_facts` | `CompanyFact` | id, report_run_id, fact_type, fact_value, unit, period, source_record_id, confidence, created_at | [`backend/app/models/company_fact.py`](/files/backend/app/models/company_fact.py.md) |
| `companyresearch_company_profiles` | `CompanyProfile` | id, owner_user_id, company_name, ticker, country, website, sector, reporting_period, created_at | [`backend/app/models/company_profile.py`](/files/backend/app/models/company_profile.py.md) |
| `companyresearch_evidence_items` | `EvidenceItem` | id, report_run_id, source_record_id, evidence_type, content, relevance_score, created_at | [`backend/app/models/evidence_item.py`](/files/backend/app/models/evidence_item.py.md) |
| `companyresearch_feedback_issues` | `FeedbackIssue` | id, report_run_id, user_id, issue_type, description, section_reference, status, resolved_at, created_at | [`backend/app/models/feedback_issue.py`](/files/backend/app/models/feedback_issue.py.md) |
| `companyresearch_growth_initiatives` | `GrowthInitiative` | id, report_run_id, initiative_name, description, strategic_priority, expected_impact, timeline, investment_required, status, created_at | [`backend/app/models/growth_initiative.py`](/files/backend/app/models/growth_initiative.py.md) |
| `companyresearch_password_reset_tokens` | `PasswordResetToken` | id, user_id, token_hash, expires_at, used_at, created_at | [`backend/app/models/password_reset_token.py`](/files/backend/app/models/password_reset_token.py.md) |
| `companyresearch_refresh_tokens` | `RefreshToken` | id, user_id, token_hash, expires_at, revoked_at, created_at | [`backend/app/models/refresh_token.py`](/files/backend/app/models/refresh_token.py.md) |
| `companyresearch_report_audit_events` | `AuditEvent` | id, report_run_id, user_id, event_type, event_details, created_at | [`backend/app/models/audit_event.py`](/files/backend/app/models/audit_event.py.md) |
| `companyresearch_report_runs` | `ReportRun` | id, user_id, company_profile_id, report_type, as_of_date, time_horizon, focus_areas, status, progress_stage, created_at, updated_at, cancelled_at | [`backend/app/models/report_run.py`](/files/backend/app/models/report_run.py.md) |
| `companyresearch_report_versions` | `ReportVersion` | id, report_run_id, version_number, content, generated_at, format, created_at | [`backend/app/models/report_version.py`](/files/backend/app/models/report_version.py.md) |
| `companyresearch_sector_drivers` | `SectorDriver` | id, report_run_id, driver_name, driver_type, description, impact_assessment, relevance_to_company, created_at | [`backend/app/models/sector_driver.py`](/files/backend/app/models/sector_driver.py.md) |
| `companyresearch_source_records` | `SourceRecord` | id, report_run_id, source_type, source_url, source_title, retrieved_at, content_hash, raw_content, created_at | [`backend/app/models/source_record.py`](/files/backend/app/models/source_record.py.md) |
| `companyresearch_users` | `User` | id, email, password_hash, role, created_at, updated_at | [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) |

# Screens

| URL | Component | File |
|-----|-----------|------|
| `/` | `Navigate` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |
| `/login` | `LoginPage` | [`frontend/src/pages/LoginPage.jsx`](/files/frontend/src/pages/LoginPage.jsx.md) |
| `/signup` | `SignupPage` | [`frontend/src/pages/SignupPage.jsx`](/files/frontend/src/pages/SignupPage.jsx.md) |
| `/password-reset` | `PasswordResetPage` | [`frontend/src/pages/PasswordResetPage.jsx`](/files/frontend/src/pages/PasswordResetPage.jsx.md) |
| `/workspace` | `ProtectedRoute` | [`frontend/src/auth/ProtectedRoute.jsx`](/files/frontend/src/auth/ProtectedRoute.jsx.md) |
| `*` | `Navigate` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |

# File map

Every documented file, grouped by folder: path, role and a short description.

## Repository root

| File | Role | Description |
|------|------|-------------|
| [`Dockerfile`](/files/Dockerfile.md) | Container build | Builds the container image from node:20-slim, python:3.11-slim; starts with ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3000"]. |

## `backend/`

| File | Role | Description |
|------|------|-------------|
| [`backend/pyproject.toml`](/files/backend/pyproject.toml.md) | Configuration | Configuration with keys: name, version, description, requires-python, dependencies, requires, build-backend, testpaths, python_files, python_functions, addopts. |
| [`backend/requirements.txt`](/files/backend/requirements.txt.md) | Python dependencies | Python packages: fastapi, uvicorn, pydantic, pydantic-settings, sqlalchemy, alembic, psycopg2-binary, python-multipart, python-dotenv, httpx, boto3, passlib,… |
| [`backend/secretsmanager.py`](/files/backend/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |

## `backend/app/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/__init__.py`](/files/backend/app/__init__.py.md) | Python module | Package init. |
| [`backend/app/agentic_db_schema.py`](/files/backend/app/agentic_db_schema.py.md) | Python module | Python module (agentic_db_schema.py). |
| [`backend/app/config.py`](/files/backend/app/config.py.md) | Configuration | Configuration: `Settings`. |
| [`backend/app/database.py`](/files/backend/app/database.py.md) | Database connection | Configures the SQLAlchemy database engine and session dependency, including PostgreSQL schema selection. |
| [`backend/app/main.py`](/files/backend/app/main.py.md) | Application entry point | Initializes the FastAPI application, configures database schema setup and health routes, and serves the frontend single-page application when static files are… |
| [`backend/app/secretsmanager.py`](/files/backend/app/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |
| [`backend/app/security.py`](/files/backend/app/security.py.md) | Python module | Python module: `get_current_user`, `require_role`. |

## `backend/app/api/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/api/__init__.py`](/files/backend/app/api/__init__.py.md) | Python module | Package init. |
| [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) | API routes | Defines the authentication API routes for account signup, login, refresh-token rotation, logout, and password resets. |
| [`backend/app/api/report_runs.py`](/files/backend/app/api/report_runs.py.md) | API routes | Defines authenticated API routes for listing, creating, retrieving, and cancelling a user's report runs. |

## `backend/app/models/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/models/__init__.py`](/files/backend/app/models/__init__.py.md) | Database models | Imports all ORM model classes so SQLAlchemy can register their relationship targets together. |
| [`backend/app/models/audit_event.py`](/files/backend/app/models/audit_event.py.md) | Database models | Defines the ORM record for audit events associated with a report run and optionally with a user. |
| [`backend/app/models/company_fact.py`](/files/backend/app/models/company_fact.py.md) | Database models | Defines the ORM record for facts collected about a company during a report run. |
| [`backend/app/models/company_profile.py`](/files/backend/app/models/company_profile.py.md) | Database models | Defines the database model for a user's saved company profile used by report runs. |
| [`backend/app/models/evidence_item.py`](/files/backend/app/models/evidence_item.py.md) | Database models | Defines database records for evidence associated with a report run. |
| [`backend/app/models/feedback_issue.py`](/files/backend/app/models/feedback_issue.py.md) | Database models | Defines user feedback issues recorded against report runs. |
| [`backend/app/models/growth_initiative.py`](/files/backend/app/models/growth_initiative.py.md) | Database models | Defines growth initiatives associated with report runs. |
| [`backend/app/models/password_reset_token.py`](/files/backend/app/models/password_reset_token.py.md) | Database models | Defines stored password-reset tokens associated with user accounts. |
| [`backend/app/models/refresh_token.py`](/files/backend/app/models/refresh_token.py.md) | Database models | Defines stored refresh tokens associated with user accounts. |
| [`backend/app/models/report_run.py`](/files/backend/app/models/report_run.py.md) | Database models | Defines the database model for a company research report run and its associated records. |
| [`backend/app/models/report_version.py`](/files/backend/app/models/report_version.py.md) | Database models | Defines the database model for a generated version of a report run. |
| [`backend/app/models/sector_driver.py`](/files/backend/app/models/sector_driver.py.md) | Database models | Defines the database model for a sector driver identified during a report run. |
| [`backend/app/models/source_record.py`](/files/backend/app/models/source_record.py.md) | Database models | Defines the database model for source material collected during a report run. |
| [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) | Database models | Defines the database model for an application user and the user's related records. |

## `backend/app/schemas/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/schemas/__init__.py`](/files/backend/app/schemas/__init__.py.md) | Request/response schemas | Marks the schemas directory as a Python package. |
| [`backend/app/schemas/auth.py`](/files/backend/app/schemas/auth.py.md) | Request/response schemas | Defines Pydantic request and response schemas for signup, login, user data, tokens, and password resets. |
| [`backend/app/schemas/report_run.py`](/files/backend/app/schemas/report_run.py.md) | Request/response schemas | Defines Pydantic request and response schemas for company profiles and research report runs. |

## `backend/app/services/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/services/__init__.py`](/files/backend/app/services/__init__.py.md) | Business logic (service) | Marks the services directory as a Python package. |
| [`backend/app/services/password_reset.py`](/files/backend/app/services/password_reset.py.md) | Business logic (service) | Provides functions for generating, storing, validating, and consuming password-reset tokens. |
| [`backend/app/services/report_runs.py`](/files/backend/app/services/report_runs.py.md) | Business logic (service) | Creates, retrieves, lists, and cancels users’ company research report runs while recording audit events. |

## `backend/tests/`

| File | Role | Description |
|------|------|-------------|
| [`backend/tests/__init__.py`](/files/backend/tests/__init__.py.md) | Tests | Package init. |
| [`backend/tests/conftest.py`](/files/backend/tests/conftest.py.md) | Tests | Provides shared pytest setup and fixtures for testing the backend app against its configured database. |
| [`backend/tests/test_auth.py`](/files/backend/tests/test_auth.py.md) | Tests | Tests the authentication API for signup, login, refresh-token rotation, password reset, and access-token authorization. |
| [`backend/tests/test_auth_journeys.py`](/files/backend/tests/test_auth_journeys.py.md) | Tests | Tests end-to-end authentication journeys and security boundaries across signup, login, token refresh, logout, password reset, and protected report-run access. |
| [`backend/tests/test_models.py`](/files/backend/tests/test_models.py.md) | Database models | Tests that the SQLAlchemy model classes and their relationships are registered for the application's database tables. |
| [`backend/tests/test_report_run_journey.py`](/files/backend/tests/test_report_run_journey.py.md) | Tests | Tests: `setup_db`, `client`, `db`, `TestReportRunJourney`. |
| [`backend/tests/test_report_runs.py`](/files/backend/tests/test_report_runs.py.md) | Tests | Tests authenticated report-run creation, listing, retrieval, and cancellation through the report-runs API. |
| [`backend/tests/test_workspace_isolation.py`](/files/backend/tests/test_workspace_isolation.py.md) | Tests | Tests: `setup_db`, `client`, `db`, `create_user_and_login` and 1 more. |
| [`backend/tests/test_zz_api_smoke.py`](/files/backend/tests/test_zz_api_smoke.py.md) | Tests | API smoke tests, written by the pipeline (AGENTIC_SDLC_API_SMOKE). |

## `frontend/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/index.html`](/files/frontend/index.html.md) | HTML page | HTML page titled "MRAgent2". |
| [`frontend/package.json`](/files/frontend/package.json.md) | Node package manifest | Package `mაგენტ2-frontend` v1.0.0; dependencies: axios, react, react-dom, react-router-dom, recharts; scripts: dev, build, test |
| [`frontend/vite.config.js`](/files/frontend/vite.config.js.md) | Build/tool configuration | Build/tool configuration (vite.config.js). |

## `frontend/scripts/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/scripts/agentic-syntax-check.cjs`](/files/frontend/scripts/agentic-syntax-check.cjs.md) | Script | Script (agentic-syntax-check.cjs). |

## `frontend/src/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) | App shell and routing | Renders the MRAgent2 application shell and configures navigation and authentication-aware routes. |
| [`frontend/src/App.smoke.test.jsx`](/files/frontend/src/App.smoke.test.jsx.md) | Tests | Render smoke test (generated by the pipeline — deterministic). |
| [`frontend/src/App.test.jsx`](/files/frontend/src/App.test.jsx.md) | Tests | Tests (App.test.jsx). |
| [`frontend/src/ReportRunList.test.jsx`](/files/frontend/src/ReportRunList.test.jsx.md) | Tests | Tests (ReportRunList.test.jsx). |
| [`frontend/src/ResearchRequestForm.test.jsx`](/files/frontend/src/ResearchRequestForm.test.jsx.md) | Tests | Tests: `renderForm`. |
| [`frontend/src/ResearchWorkspaceJourney.test.jsx`](/files/frontend/src/ResearchWorkspaceJourney.test.jsx.md) | Tests | Tests (ResearchWorkspaceJourney.test.jsx). |
| [`frontend/src/agentic-base.css`](/files/frontend/src/agentic-base.css.md) | Stylesheet | Styles. |
| [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) | Frontend entry point | Frontend entry point (main.jsx). |

## `frontend/src/auth/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/auth/AuthContext.jsx`](/files/frontend/src/auth/AuthContext.jsx.md) | UI component | Provides application-wide authentication state and session sign-in, sign-out, and restoration actions. |
| [`frontend/src/auth/AuthContext.test.jsx`](/files/frontend/src/auth/AuthContext.test.jsx.md) | Tests | Tests: `AuthProbe`, `renderAuthProbe`. |
| [`frontend/src/auth/ProtectedRoute.jsx`](/files/frontend/src/auth/ProtectedRoute.jsx.md) | UI component | Restricts access to child content until the user has an authenticated session. |

## `frontend/src/components/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/components/ReportRunList.jsx`](/files/frontend/src/components/ReportRunList.jsx.md) | UI component | Displays research requests as loading, error, empty, or tabular list states with cancellation controls for queued runs. |
| [`frontend/src/components/ResearchRequestForm.jsx`](/files/frontend/src/components/ResearchRequestForm.jsx.md) | UI component | Renders a form for entering company and report details and submitting a research request. |

## `frontend/src/pages/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/pages/LoginPage.jsx`](/files/frontend/src/pages/LoginPage.jsx.md) | Page (screen) | Renders the sign-in screen for users accessing their private company research workspace. |
| [`frontend/src/pages/PasswordResetPage.jsx`](/files/frontend/src/pages/PasswordResetPage.jsx.md) | Page (screen) | Renders account-recovery forms for requesting password-reset instructions and confirming a reset with a token and new password. |
| [`frontend/src/pages/ResearchWorkspacePage.jsx`](/files/frontend/src/pages/ResearchWorkspacePage.jsx.md) | Page (screen) | Renders the authenticated research workspace for submitting requests, viewing and filtering report runs, and cancelling requests. |
| [`frontend/src/pages/SignupPage.jsx`](/files/frontend/src/pages/SignupPage.jsx.md) | Page (screen) | Renders the account-creation screen for users who want to submit and track private company research requests. |

## `frontend/src/services/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/services/api.js`](/files/frontend/src/services/api.js.md) | API client | Provides the frontend API client for authentication, password reset, and report-run operations, including bearer-token refresh handling. |
| [`frontend/src/services/http.js`](/files/frontend/src/services/http.js.md) | API client | Provides a shared fetch-based HTTP client that prefixes API paths, serializes query parameters and JSON bodies, and converts failed responses into readable… |

## `frontend/src/styles/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/styles/app.css`](/files/frontend/src/styles/app.css.md) | Stylesheet | Styles for .app-shell, .app-header, .header-inner, .brand, .brand-mark, .brand-name, .app-nav, .nav-link. |

## `frontend/src/test/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/test/setup.js`](/files/frontend/src/test/setup.js.md) | Script | Script (setup.js). |
