---
type: Source File
title: backend/tests/conftest.py
description: Provides shared pytest setup and fixtures for testing the backend app against its configured database.
resource: backend/tests/conftest.py
tags:
- python
- tests
role: Tests
language: python
lines: 277
symbols: 17
source_sha256: 0d44e3761e4159d499eb73b139b480e87d380c5c11d71acc817378076d496790
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Provides shared pytest setup and fixtures for testing the backend app against its configured database.

# Functions and classes

### `_require_app` — function · line 63

```
def _require_app()
```

Returns the imported FastAPI app or raises a RuntimeError containing the app import failure.

### `_postgres_length_checks` — function · line 69

```
def _postgres_length_checks()
```

Adds named SQL check constraints to string columns so SQLite tests enforce the length limits expected by PostgreSQL.

### `_fresh_tables` — function · line 91

```
def _fresh_tables()
```

On a SQLite engine, recreates the app's metadata tables for a fresh test database and otherwise leaves tables untouched.

### `_TestTimeout` — class · line 117

```
class _TestTimeout(Exception)
```

Defines the exception raised when a test setup, call, or teardown exceeds its configured time limit.

### `_time_limited` — function · line 121

```
def _time_limited(phase)
```

Builds a pytest hook wrapper that applies the configured alarm timeout to a test phase when supported.

### `_sqlite_file` — function · line 162

```
def _sqlite_file()
```

Returns the file path of the app's SQLite database, or None when the engine is not a file-backed SQLite database.

### `_copy_sqlite` — function · line 172

```
def _copy_sqlite(source, target)
```

Copies a SQLite database file for the test harness's database-state handling.

### `_agentic_startup_state` — function · line 187

```
def _agentic_startup_state(tmp_path_factory)
```

Provides the test harness's shared startup-state handling for app initialization.

### `_agentic_fresh_tables` — function · line 222

```
def _agentic_fresh_tables()
```

Provides the test harness fixture that prepares fresh database tables for tests.

### `_client` — function · line 233

```
def _client()
```

Provides the test harness's FastAPI TestClient with application startup handling.

### `client` — function · line 241

```
def client()
```

Exposes the shared test client fixture for requests to the application.

### `test_client` — function · line 246

```
def test_client()
```

Provides an alias fixture for the shared FastAPI test client.

### `_session` — function · line 250

```
def _session()
```

Creates and yields a SQLAlchemy session from the app's configured session factory, then closes it.

### `db` — function · line 261

```
def db()
```

Provides a database session fixture for tests.

### `db_session` — function · line 266

```
def db_session()
```

Provides an alias fixture for the database session.

### `session` — function · line 271

```
def session()
```

Provides an alias fixture for the database session.

### `override_get_db` — function · line 275

```
def override_get_db()
```

Provides the test harness's database dependency override for the app's `get_db` dependency.

# Dependencies

Libraries: `importlib`, `os`, `signal`, `sys`, `threading`, `pathlib`, `pytest`

# Related

- [Architecture overview](/architecture.md)
