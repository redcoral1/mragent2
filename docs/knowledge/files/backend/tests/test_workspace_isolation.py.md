---
type: Source File
title: backend/tests/test_workspace_isolation.py
description: 'Tests: `setup_db`, `client`, `db`, `create_user_and_login` and 1 more.'
resource: backend/tests/test_workspace_isolation.py
tags:
- python
- tests
role: Tests
language: python
lines: 331
symbols: 13
source_sha256: 27b69a3d4ddd6b78262e027a68821f8edf28aa41257dc0bb359d3d8dafd0d1b0
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Tests: `setup_db`, `client`, `db`, `create_user_and_login` and 1 more.

# Functions and classes

### `setup_db` — function · line 28

```
def setup_db()
```

Sets up db.

### `client` — function · line 35

```
def client()
```

Handles client.

### `db` — function · line 40

```
def db()
```

Handles db.

### `create_user_and_login` — function · line 48

```
def create_user_and_login(client: TestClient, email: str, password: str='password12345') -> tuple[dict, str]
```

Helper to create a user and return auth headers and user ID.

### `TestWorkspaceIsolation` — class · line 67

```
class TestWorkspaceIsolation
```

Test that users cannot access each other's data (FR-20).

#### `TestWorkspaceIsolation.test_user_cannot_list_other_users_report_runs` — method · line 70

```
def test_user_cannot_list_other_users_report_runs(self, client: TestClient)
```

Test that listing only returns the authenticated user's report runs.

#### `TestWorkspaceIsolation.test_user_cannot_get_other_users_report_run` — method · line 109

```
def test_user_cannot_get_other_users_report_run(self, client: TestClient)
```

Test that a user cannot access another user's report run by ID.

#### `TestWorkspaceIsolation.test_user_cannot_cancel_other_users_report_run` — method · line 133

```
def test_user_cannot_cancel_other_users_report_run(self, client: TestClient)
```

Test that a user cannot cancel another user's report run.

#### `TestWorkspaceIsolation.test_user_cannot_modify_other_users_report_run_via_db` — method · line 164

```
def test_user_cannot_modify_other_users_report_run_via_db(self, client: TestClient, db: Session)
```

Test that direct DB queries respect user isolation.

#### `TestWorkspaceIsolation.test_multiple_users_same_company_name_isolated` — method · line 195

```
def test_multiple_users_same_company_name_isolated(self, client: TestClient)
```

Test that multiple users can create report runs for the same company name.

#### `TestWorkspaceIsolation.test_user_delete_cascades_to_report_runs` — method · line 235

```
def test_user_delete_cascades_to_report_runs(self, client: TestClient, db: Session)
```

Test that deleting a user cascades to their report runs.

#### `TestWorkspaceIsolation.test_status_filter_is_user_scoped` — method · line 269

```
def test_status_filter_is_user_scoped(self, client: TestClient)
```

Test that status filtering is scoped to the authenticated user.

#### `TestWorkspaceIsolation.test_pagination_is_user_scoped` — method · line 301

```
def test_pagination_is_user_scoped(self, client: TestClient)
```

Test that pagination is scoped to the authenticated user.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/report_run.py](/files/backend/app/models/report_run.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)

Libraries: `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
