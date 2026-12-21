import pytest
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

from sqlalchemy.orm import configure_mappers

from app.database import Base, engine, SessionLocal
from app.models.audit_event import AuditEvent
from app.models.company_fact import CompanyFact
from app.models.company_profile import CompanyProfile
from app.models.evidence_item import EvidenceItem
from app.models.feedback_issue import FeedbackIssue
from app.models.growth_initiative import GrowthInitiative
from app.models.password_reset_token import PasswordResetToken
from app.models.refresh_token import RefreshToken
from app.models.report_run import ReportRun
from app.models.report_version import ReportVersion
from app.models.sector_driver import SectorDriver
from app.models.source_record import SourceRecord
from app.models.user import User


class TestAllModelsDeclared:
    """Test that all designed tables have ORM models."""

    def test_all_model_relationships_configure(self):
        configure_mappers()
        assert "company_facts" in SourceRecord.__mapper__.relationships
        assert "evidence_items" in SourceRecord.__mapper__.relationships

    def test_user_model_declared(self):
        """companyresearch_users table has ORM model."""
        assert hasattr(User, "__tablename__")
        assert User.__tablename__ == "companyresearch_users"

    def test_refresh_token_model_declared(self):
        """companyresearch_refresh_tokens table has ORM model."""
        assert hasattr(RefreshToken, "__tablename__")
        assert RefreshToken.__tablename__ == "companyresearch_refresh_tokens"

    def test_password_reset_token_model_declared(self):
        """companyresearch_password_reset_tokens table has ORM model."""
        assert hasattr(PasswordResetToken, "__tablename__")
        assert PasswordResetToken.__tablename__ == "companyresearch_password_reset_tokens"

    def test_company_profile_model_declared(self):
        """companyresearch_company_profiles table has ORM model."""
        assert hasattr(CompanyProfile, "__tablename__")
        assert CompanyProfile.__tablename__ == "companyresearch_company_profiles"

    def test_report_run_model_declared(self):
        """companyresearch_report_runs table has ORM model."""
        assert hasattr(ReportRun, "__tablename__")
        assert ReportRun.__tablename__ == "companyresearch_report_runs"

    def test_audit_event_model_declared(self):
        """companyresearch_report_audit_events table has ORM model."""
        assert hasattr(AuditEvent, "__tablename__")
        assert AuditEvent.__tablename__ == "companyresearch_report_audit_events"

    def test_source_record_model_declared(self):
        """companyresearch_source_records table has ORM model."""
        assert hasattr(SourceRecord, "__tablename__")
        assert SourceRecord.__tablename__ == "companyresearch_source_records"

    def test_evidence_item_model_declared(self):
        """companyresearch_evidence_items table has ORM model."""
        assert hasattr(EvidenceItem, "__tablename__")
        assert EvidenceItem.__tablename__ == "companyresearch_evidence_items"

    def test_company_fact_model_declared(self):
        """companyresearch_company_facts table has ORM model."""
        assert hasattr(CompanyFact, "__tablename__")
        assert CompanyFact.__tablename__ == "companyresearch_company_facts"

    def test_growth_initiative_model_declared(self):
        """companyresearch_growth_initiatives table has ORM model."""
        assert hasattr(GrowthInitiative, "__tablename__")
        assert GrowthInitiative.__tablename__ == "companyresearch_growth_initiatives"

    def test_sector_driver_model_declared(self):
        """companyresearch_sector_drivers table has ORM model."""
        assert hasattr(SectorDriver, "__tablename__")
        assert SectorDriver.__tablename__ == "companyresearch_sector_drivers"

    def test_report_version_model_declared(self):
        """companyresearch_report_versions table has ORM model."""
        assert hasattr(ReportVersion, "__tablename__")
        assert ReportVersion.__tablename__ == "companyresearch_report_versions"

    def test_feedback_issue_model_declared(self):
        """companyresearch_feedback_issues table has ORM model."""
        assert hasattr(FeedbackIssue, "__tablename__")
        assert FeedbackIssue.__tablename__ == "companyresearch_feedback_issues"
