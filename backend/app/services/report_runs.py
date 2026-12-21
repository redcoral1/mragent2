import logging
from datetime import datetime
from typing import Optional
from uuid import UUID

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

from sqlalchemy import and_, func
from sqlalchemy.orm import Session

from app.models.audit_event import AuditEvent
from app.models.company_profile import CompanyProfile
from app.models.report_run import ReportRun
from app.schemas.report_run import CreateReportRunRequest

logger = logging.getLogger(__name__)


def create_company_profile(
    db: Session,
    user_id: UUID,
    request: CreateReportRunRequest,
) -> CompanyProfile:
    """Create a company profile from the request data."""
    profile = CompanyProfile(
        owner_user_id=user_id,
        company_name=request.company_name,
        ticker=request.ticker,
        country=request.country,
        website=request.website,
        sector=request.sector,
        reporting_period=request.reporting_period,
    )
    db.add(profile)
    db.flush()
    return profile


def create_report_run(
    db: Session,
    user_id: UUID,
    request: CreateReportRunRequest,
) -> ReportRun:
    """Create a new report run with queued status."""
    profile = create_company_profile(db, user_id, request)
    
    focus_areas = request.focus_areas or []
    
    report_run = ReportRun(
        user_id=user_id,
        company_profile_id=profile.id,
        report_type=request.report_type,
        as_of_date=request.as_of_date,
        time_horizon=request.time_horizon,
        focus_areas=focus_areas,
        status="queued",
    )
    db.add(report_run)
    db.flush()
    
    audit_event = AuditEvent(
        report_run_id=report_run.id,
        user_id=user_id,
        event_type="request_created",
        event_details={"company_name": request.company_name, "report_type": request.report_type},
    )
    db.add(audit_event)
    db.commit()
    db.refresh(report_run)
    
    logger.info(
        "Report run created: id=%s user_id=%s company=%s",
        report_run.id,
        user_id,
        request.company_name,
    )
    
    return report_run


def get_report_run(db: Session, report_run_id: UUID, user_id: UUID) -> Optional[ReportRun]:
    """Get a report run by ID, ensuring ownership."""
    return db.query(ReportRun).filter(
        ReportRun.id == report_run_id,
        ReportRun.user_id == user_id,
    ).first()


def list_report_runs(
    db: Session,
    user_id: UUID,
    status: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
) -> tuple[list[ReportRun], int]:
    """List report runs for a user with optional status filter."""
    query = db.query(ReportRun).filter(ReportRun.user_id == user_id)
    
    if status:
        query = query.filter(ReportRun.status == status)
    
    total = query.count()
    
    items = query.order_by(ReportRun.created_at.desc()).offset(offset).limit(limit).all()
    
    return items, total


def cancel_report_run(db: Session, report_run_id: UUID, user_id: UUID) -> Optional[ReportRun]:
    """Cancel a queued report run."""
    report_run = db.query(ReportRun).filter(
        ReportRun.id == report_run_id,
        ReportRun.user_id == user_id,
    ).first()
    
    if not report_run:
        return None
    
    if report_run.status != "queued":
        return None
    
    report_run.status = "cancelled"
    report_run.cancelled_at = datetime.utcnow()
    report_run.updated_at = datetime.utcnow()
    
    audit_event = AuditEvent(
        report_run_id=report_run.id,
        user_id=user_id,
        event_type="request_cancelled",
        event_details={"previous_status": "queued"},
    )
    db.add(audit_event)
    db.commit()
    db.refresh(report_run)
    
    logger.info(
        "Report run cancelled: id=%s user_id=%s",
        report_run.id,
        user_id,
    )
    
    return report_run
