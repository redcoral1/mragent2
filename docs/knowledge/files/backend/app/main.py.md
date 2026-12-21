---
type: Source File
title: backend/app/main.py
description: Initializes the FastAPI application, configures database schema setup and health routes, and serves the frontend single-page application when static files are available.
resource: backend/app/main.py
tags:
- python
- application-entry-point
role: Application entry point
language: python
lines: 945
symbols: 33
source_sha256: cba79a23927d3cb0cb3d561ff89e498da3be1ccb94a99d8ccbf49ba7ecc491b7
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T12:35:03Z'
status: stable
---

# Purpose

Initializes the FastAPI application, configures database schema setup and health routes, and serves the frontend single-page application when static files are available.

# Functions and classes

### `_agentic_unify_metadata` — function · line 33

```
def _agentic_unify_metadata()
```

Scans loaded `app` modules and copies tables from their SQLAlchemy metadata into `Base.metadata` when those tables are not already registered.

### `_agentic_type_family` — function · line 60

```
def _agentic_type_family(_type)
```

Takes a SQLAlchemy column type and returns a coarse family label such as `uuid`, `integer`, or `text`.

### `_agentic_key_type_mismatches` — function · line 75

```
def _agentic_key_type_mismatches(_tables)
```

Takes SQLAlchemy tables and returns descriptions of foreign keys whose source and target columns have different type families.

### `_agentic_drop_drifted_tables` — function · line 91

```
def _agentic_drop_drifted_tables(_log, _tables)
```

Takes a logger and SQLAlchemy tables, and in a PostgreSQL QA run drops existing tables whose primary-key or foreign-key column types differ from the models.

### `_agentic_create_each` — function · line 126

```
def _agentic_create_each(_log, _tables)
```

Takes a logger and SQLAlchemy tables, tries to create them together and then individually if needed, and logs table-creation failures.

### `_agentic_create_tables_safely` — function · line 160

```
def _agentic_create_tables_safely()
```

Takes a logger and creates the registered database tables using the safe creation and error-handling helpers.

### `_ensure_additive_schema_updates` — function · line 201

```
def _ensure_additive_schema_updates()
```

Applies additive database schema updates without intentionally removing existing schema or data.

### `_agentic_additive_schema_updates_unsafe` — function · line 211

```
def _agentic_additive_schema_updates_unsafe()
```

Performs the additive schema-update operations that are separated from the safer schema-update wrapper.

### `lifespan` — function · line 258

```
async def lifespan(app: FastAPI)
```

Takes the FastAPI application and runs its startup and shutdown lifecycle, including database schema initialization.

### `health_check` — API endpoint · line 291

```
def health_check()
```

Handles the application health route and returns a health-status response.

### `api_health_check` — API endpoint · line 297

```
def api_health_check()
```

Handles the API health route and returns an API health-status response.

### `_spa_media_type` — function · line 327

```
def _spa_media_type(path)
```

Takes a static-file path and returns the media type used to serve it to the browser.

### `_spa_file_response` — function · line 331

```
def _spa_file_response(path)
```

Takes a static file and returns an HTTP response that serves that file.

### `_spa_find_static_dir` — function · line 336

```
def _spa_find_static_dir() -> _SpaPath
```

Searches for the frontend static-file directory and returns the directory path when found.

### `_agentic_spa_root` — API endpoint · line 358

```
async def _agentic_spa_root()
```

Handles the root route by serving the single-page application entry file when frontend assets are available.

### `_agentic_spa_fallback` — API endpoint · line 366

```
async def _agentic_spa_fallback(full_path: str)
```

Handles frontend routes not matched by API routes by serving the single-page application fallback.

### `_agentic_bootstrap_tables` — function · line 409

```
def _agentic_bootstrap_tables() -> None
```

Creates or prepares database tables for application startup using the schema helpers.

### `_agentic_fill_label` — function · line 473

```
def _agentic_fill_label(_text)
```

Takes table or column context and returns a label value for filling a database field.

### `_agentic_fill_entity` — function · line 477

```
def _agentic_fill_entity(_table_name)
```

Takes table or column context and returns an entity value for filling a database field.

### `_agentic_fill_hint` — function · line 489

```
def _agentic_fill_hint(_table_name, _column_name)
```

Takes table or column context and returns a hint value used to choose a fill value.

### `_agentic_fill_check_sql` — function · line 500

```
def _agentic_fill_check_sql(_table, _column)
```

Takes a database check constraint and returns SQL-related information used to choose a valid fill value.

### `_agentic_fill_check_values` — function · line 517

```
def _agentic_fill_check_values(_table, _column)
```

Takes check-constraint information and returns candidate values that satisfy the constraint.

### `_agentic_fill_check_bounds` — function · line 531

```
def _agentic_fill_check_bounds(_table, _column)
```

Takes check-constraint information and returns bounds used to select a valid fill value.

### `_agentic_fill_number` — function · line 556

```
def _agentic_fill_number(_type, _name, _index, _hint)
```

Takes numeric column context and returns a numeric fill value.

### `_agentic_fill_text` — function · line 582

```
def _agentic_fill_text(_table, _column, _index, _hint)
```

Takes text column context and returns a text fill value.

### `_agentic_fill_value` — function · line 628

```
def _agentic_fill_value(_table, _column, _index, _lookup)
```

Takes column and table context and returns a fill value appropriate to the column.

### `_agentic_fill_auto_pk` — function · line 702

```
def _agentic_fill_auto_pk(_table)
```

Takes a table and primary-key column and returns a value for an automatically populated primary key.

### `_agentic_fill_rejected_columns` — function · line 711

```
def _agentic_fill_rejected_columns(_table, _message)
```

Takes table and insertion-failure information and returns columns to omit from a retry.

### `_agentic_fill_next_id` — function · line 731

```
def _agentic_fill_next_id(_column)
```

Takes table or column context and returns the next identifier value for filling a row.

### `_agentic_fill_vary` — function · line 738

```
def _agentic_fill_vary(_table, _column, _value, _index, _attempt, _lookup)
```

Takes a base fill value and variation context and returns a varied value.

### `_agentic_fill_repair` — function · line 769

```
def _agentic_fill_repair(_table, _auto, _row, _index, _attempt, _exc, _lookup)
```

Takes row data and database failure information and returns repaired data for another insertion attempt.

### `_agentic_fill_insert` — function · line 796

```
def _agentic_fill_insert(_table, _auto, _rows, _lookup)
```

Takes a table and generated row data and attempts to insert the row into the database.

### `_agentic_fill_empty_tables` — function · line 824

```
def _agentic_fill_empty_tables()
```

Finds empty database tables and attempts to populate them with generated rows.

# Dependencies

Project files this file uses:

- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)
- [backend/app/api/report_runs.py](/files/backend/app/api/report_runs.py.md)
- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `logging`, `contextlib`, `fastapi`, `fastapi.middleware.cors`, `mimetypes`, `pathlib`, `fastapi.responses`

# Related

- [Architecture overview](/architecture.md)
