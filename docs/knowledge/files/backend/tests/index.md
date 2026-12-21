# backend/tests/

* [__init__.py](/files/backend/tests/__init__.py.md) - Package init.
* [conftest.py](/files/backend/tests/conftest.py.md) - Provides shared pytest setup and fixtures for testing the backend app against its configured database.
* [test_auth.py](/files/backend/tests/test_auth.py.md) - Tests the authentication API for signup, login, refresh-token rotation, password reset, and access-token authorization.
* [test_auth_journeys.py](/files/backend/tests/test_auth_journeys.py.md) - Tests end-to-end authentication journeys and security boundaries across signup, login, token refresh, logout, password reset, and protected report-run access.
* [test_models.py](/files/backend/tests/test_models.py.md) - Tests that the SQLAlchemy model classes and their relationships are registered for the application's database tables.
* [test_report_run_journey.py](/files/backend/tests/test_report_run_journey.py.md) - Tests: `setup_db`, `client`, `db`, `TestReportRunJourney`.
* [test_report_runs.py](/files/backend/tests/test_report_runs.py.md) - Tests authenticated report-run creation, listing, retrieval, and cancellation through the report-runs API.
* [test_workspace_isolation.py](/files/backend/tests/test_workspace_isolation.py.md) - Tests: `setup_db`, `client`, `db`, `create_user_and_login` and 1 more.
* [test_zz_api_smoke.py](/files/backend/tests/test_zz_api_smoke.py.md) - API smoke tests, written by the pipeline (AGENTIC_SDLC_API_SMOKE).
