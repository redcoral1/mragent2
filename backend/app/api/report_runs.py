import uuid
from datetime import datetime, timezone
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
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

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.audit_event import AuditEvent
from app.models.company_profile import CompanyProfile
from app.models.report_run import ReportRun
from app.schemas.report_run import (
    CompanyProfileResponse as CompanyProfileSchema,
    CreateReportRunRequest,
    ReportRunListResponse,
    ReportRunResponse as ReportRunSchema,
)
from app.security import get_current_user

router = APIRouter(prefix="/report-runs", tags=["report-runs"])


@router.get("", response_model=ReportRunListResponse)
def list_report_runs(
    status_filter: Optional[str] = Query(None, alias="status"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    query = select(ReportRun).where(ReportRun.user_id == current_user.id)
    if status_filter:
        query = query.where(ReportRun.status == status_filter)
    query = query.order_by(ReportRun.created_at.desc()).offset(offset).limit(limit)
    results = db.execute(query).scalars().all()
    total_query = select(ReportRun).where(ReportRun.user_id == current_user.id)
    if status_filter:
        total_query = total_query.where(ReportRun.status == status_filter)
    total = len(db.execute(total_query).scalars().all())
    items = []
    for run in results:
        company = db.execute(
            select(CompanyProfile).where(CompanyProfile.id == run.company_profile_id)
        ).scalar_one_or_none()
        company_schema = CompanyProfileSchema(
            id=company.id if company else None,
            company_name=company.company_name if company else "Unknown",
            ticker=company.ticker if company else None,
            country=company.country if company else None,
            website=company.website if company else None,
            sector=company.sector if company else None,
            reporting_period=company.reporting_period if company else None,
        )
        items.append(
            ReportRunSchema(
                id=run.id,
                company=company_schema,
                report_type=run.report_type,
                as_of_date=run.as_of_date,
                time_horizon=run.time_horizon,
                focus_areas=run.focus_areas or [],
                status=run.status,
                progress_stage=run.progress_stage,
                created_at=run.created_at,
                updated_at=run.updated_at,
                cancelled_at=run.cancelled_at,
            )
        )
    return ReportRunListResponse(items=items, total=total, limit=limit, offset=offset)


@router.post("", response_model=ReportRunSchema, status_code=status.HTTP_201_CREATED)
def create_report_run(
    request: CreateReportRunRequest,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    company = CompanyProfile(
        owner_user_id=current_user.id,
        company_name=request.company_name,
        ticker=request.ticker,
        country=request.country,
        website=str(request.website) if request.website else None,
        sector=request.sector,
        reporting_period=request.reporting_period,
    )
    db.add(company)
    db.flush()
    run = ReportRun(
        user_id=current_user.id,
        company_profile_id=company.id,
        report_type=request.report_type,
        as_of_date=request.as_of_date,
        time_horizon=request.time_horizon,
        focus_areas=request.focus_areas or [],
        status="queued",
    )
    db.add(run)
    audit = AuditEvent(
        report_run_id=run.id,
        user_id=current_user.id,
        event_type="request_created",
        event_details={"company_name": request.company_name},
    )
    db.add(audit)
    db.commit()
    db.refresh(run)
    db.refresh(company)
    company_schema = CompanyProfileSchema(
        id=company.id,
        company_name=company.company_name,
        ticker=company.ticker,
        country=company.country,
        website=company.website,
        sector=company.sector,
        reporting_period=company.reporting_period,
    )
    return ReportRunSchema(
        id=run.id,
        company=company_schema,
        report_type=run.report_type,
        as_of_date=run.as_of_date,
        time_horizon=run.time_horizon,
        focus_areas=run.focus_areas or [],
        status=run.status,
        progress_stage=run.progress_stage,
        created_at=run.created_at,
        updated_at=run.updated_at,
        cancelled_at=run.cancelled_at,
    )


@router.get("/{report_run_id}", response_model=ReportRunSchema)
def get_report_run(
    report_run_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    try:
        run_uuid = uuid.UUID(report_run_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report run not found")
    run = db.execute(
        select(ReportRun).where(ReportRun.id == run_uuid, ReportRun.user_id == current_user.id)
    ).scalar_one_or_none()
    if not run:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report run not found")
    company = db.execute(
        select(CompanyProfile).where(CompanyProfile.id == run.company_profile_id)
    ).scalar_one_or_none()
    company_schema = CompanyProfileSchema(
        id=company.id if company else None,
        company_name=company.company_name if company else "Unknown",
        ticker=company.ticker if company else None,
        country=company.country if company else None,
        website=company.website if company else None,
        sector=company.sector if company else None,
        reporting_period=company.reporting_period if company else None,
    )
    return ReportRunSchema(
        id=run.id,
        company=company_schema,
        report_type=run.report_type,
        as_of_date=run.as_of_date,
        time_horizon=run.time_horizon,
        focus_areas=run.focus_areas or [],
        status=run.status,
        progress_stage=run.progress_stage,
        created_at=run.created_at,
        updated_at=run.updated_at,
        cancelled_at=run.cancelled_at,
    )


@router.post("/{report_run_id}/cancel", response_model=ReportRunSchema)
def cancel_report_run(
    report_run_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    try:
        run_uuid = uuid.UUID(report_run_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report run not found")
    run = db.execute(
        select(ReportRun).where(ReportRun.id == run_uuid, ReportRun.user_id == current_user.id)
    ).scalar_one_or_none()
    if not run:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report run not found")
    if run.status != "queued":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Request is not cancellable")
    run.status = "cancelled"
    run.cancelled_at = datetime.now(timezone.utc)
    run.updated_at = datetime.now(timezone.utc)
    audit = AuditEvent(
        report_run_id=run.id,
        user_id=current_user.id,
        event_type="request_cancelled",
        event_details={},
    )
    db.add(audit)
    db.commit()
    db.refresh(run)
    company = db.execute(
        select(CompanyProfile).where(CompanyProfile.id == run.company_profile_id)
    ).scalar_one_or_none()
    company_schema = CompanyProfileSchema(
        id=company.id if company else None,
        company_name=company.company_name if company else "Unknown",
        ticker=company.ticker if company else None,
        country=company.country if company else None,
        website=company.website if company else None,
        sector=company.sector if company else None,
        reporting_period=company.reporting_period if company else None,
    )
    return ReportRunSchema(
        id=run.id,
        company=company_schema,
        report_type=run.report_type,
        as_of_date=run.as_of_date,
        time_horizon=run.time_horizon,
        focus_areas=run.focus_areas or [],
        status=run.status,
        progress_stage=run.progress_stage,
        created_at=run.created_at,
        updated_at=run.updated_at,
        cancelled_at=run.cancelled_at,
    )
