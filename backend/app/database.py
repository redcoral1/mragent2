# AGENTIC_SDLC_WIN_RUNTIME: restore the Windows runtime environment when tests launch Python with a minimal PATH.
import os as _agentic_os
import sys as _agentic_sys

if _agentic_sys.platform.startswith("win"):
    _agentic_root = _agentic_os.environ.get("SystemRoot") or _agentic_os.environ.get("WINDIR") or r"C:\Windows"
    _agentic_os.environ.setdefault("SystemRoot", _agentic_root)
    _agentic_os.environ.setdefault("WINDIR", _agentic_root)
    _agentic_path = _agentic_os.environ.get("PATH", "")
    _agentic_extra = []
    for _agentic_candidate in (_agentic_root, _agentic_os.path.join(_agentic_root, "System32")):
        if _agentic_candidate and _agentic_candidate not in _agentic_path:
            _agentic_extra.append(_agentic_candidate)
    if _agentic_extra:
        _agentic_os.environ["PATH"] = _agentic_path + (";" if _agentic_path else "") + ";".join(_agentic_extra)

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from secretsmanager import get_database_url


class Base(DeclarativeBase):
    pass


DATABASE_URL = get_database_url()

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# AGENTIC_SDLC_DB_SCHEMA: this build's own PostgreSQL schema, so a re-run starts with
# fresh tables (and its mock data) instead of an earlier design's tables.
# Maintenance and redeploys keep the same schema, so their data stays.
from sqlalchemy import event as _agentic_schema_event
from app.agentic_db_schema import DB_SCHEMA as _AGENTIC_DB_SCHEMA


if engine.dialect.name == "postgresql" and _AGENTIC_DB_SCHEMA:
    @_agentic_schema_event.listens_for(engine, "connect", insert=True)
    def _agentic_use_build_schema(dbapi_connection, connection_record):
        autocommit = dbapi_connection.autocommit
        dbapi_connection.autocommit = True
        cursor = dbapi_connection.cursor()
        try:
            try:
                cursor.execute(f'CREATE SCHEMA IF NOT EXISTS "{_AGENTIC_DB_SCHEMA}"')
            except Exception as _schema_exc:  # noqa: BLE001 - no CREATE right: stay on public
                import logging as _schema_logging
                _schema_logging.getLogger("agentic_sdlc.bootstrap").warning(
                    "could not create schema %s, using public: %s", _AGENTIC_DB_SCHEMA, _schema_exc
                )
            # An unknown first schema is skipped, so this falls back to public.
            cursor.execute(f'SET search_path TO "{_AGENTIC_DB_SCHEMA}", public')
        finally:
            cursor.close()
            dbapi_connection.autocommit = autocommit
