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

from sqlalchemy import JSON
import uuid
from datetime import datetime

from sqlalchemy import Column, Date, DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import relationship

from app.database import Base


class ReportRun(Base):
    __tablename__ = "companyresearch_report_runs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("companyresearch_users.id"),
        nullable=False,
    )
    company_profile_id = Column(
        UUID(as_uuid=True),
        ForeignKey("companyresearch_company_profiles.id"),
        nullable=False,
    )
    report_type = Column(String(30), nullable=False)
    as_of_date = Column(Date, nullable=True)
    time_horizon = Column(String(100), nullable=True)
    focus_areas = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    status = Column(String(30), nullable=False, default="queued")
    progress_stage = Column(String(30), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    cancelled_at = Column(DateTime(timezone=True), nullable=True)

    user = relationship("User", back_populates="report_runs")
    company_profile = relationship("CompanyProfile", back_populates="report_runs")
    audit_events = relationship("AuditEvent", back_populates="report_run", cascade="all, delete-orphan")
    source_records = relationship("SourceRecord", back_populates="report_run", cascade="all, delete-orphan")
    evidence_items = relationship("EvidenceItem", back_populates="report_run", cascade="all, delete-orphan")
    company_facts = relationship("CompanyFact", back_populates="report_run", cascade="all, delete-orphan")
    growth_initiatives = relationship("GrowthInitiative", back_populates="report_run", cascade="all, delete-orphan")
    sector_drivers = relationship("SectorDriver", back_populates="report_run", cascade="all, delete-orphan")
    report_versions = relationship("ReportVersion", back_populates="report_run", cascade="all, delete-orphan")
    feedback_issues = relationship("FeedbackIssue", back_populates="report_run", cascade="all, delete-orphan")
