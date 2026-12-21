import uuid
from datetime import datetime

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

from sqlalchemy import Column, DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base


class SourceRecord(Base):
    __tablename__ = "companyresearch_source_records"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    report_run_id = Column(
        UUID(as_uuid=True),
        ForeignKey("companyresearch_report_runs.id", ondelete="CASCADE"),
        nullable=False,
    )
    source_type = Column(String(50), nullable=False)
    source_url = Column(Text, nullable=True)
    source_title = Column(String(500), nullable=True)
    retrieved_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    content_hash = Column(String(64), nullable=True)
    raw_content = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    report_run = relationship("ReportRun", back_populates="source_records")
    company_facts = relationship("CompanyFact", back_populates="source_record")
    evidence_items = relationship("EvidenceItem", back_populates="source_record")
