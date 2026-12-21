import pytest
from fastapi.testclient import TestClient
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

from sqlalchemy.orm import Session

from app.database import Base, engine, SessionLocal
from app.main import app
from app.models.report_run import ReportRun
from app.models.user import User


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def db():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def auth_headers(client: TestClient):
    """Create a user and return auth headers."""
    client.post(
        "/api/auth/signup",
        json={
            "email": "reportuser@example.com",
            "password": "password12345",
        },
    )
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "reportuser@example.com",
            "password": "password12345",
        },
    )
    access_token = login_response.json()["access_token"]
    return {"Authorization": f"Bearer {access_token}"}


class TestCreateReportRun:
    def test_create_report_run_success(self, client: TestClient, auth_headers: dict):
        """Test successful creation of a report run."""
        response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "Acme Corporation",
                "report_type": "full_report",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["company"]["company_name"] == "Acme Corporation"
        assert data["report_type"] == "full_report"
        assert data["status"] == "queued"
        assert data["focus_areas"] == []
    
    def test_create_report_run_with_all_fields(self, client: TestClient, auth_headers: dict):
        """Test creation with all optional fields."""
        response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "Tech Corp",
                "ticker": "TECH",
                "country": "United States",
                "website": "https://techcorp.com",
                "sector": "Technology",
                "reporting_period": "FY2024",
                "report_type": "executive_brief",
                "as_of_date": "2024-06-30",
                "time_horizon": "5 years",
                "focus_areas": ["Revenue Growth", "Market Share"],
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["company"]["ticker"] == "TECH"
        assert data["company"]["country"] == "United States"
        assert data["company"]["website"] == "https://techcorp.com"
        assert data["company"]["sector"] == "Technology"
        assert data["company"]["reporting_period"] == "FY2024"
        assert data["as_of_date"] == "2024-06-30"
        assert data["time_horizon"] == "5 years"
        assert data["focus_areas"] == ["Revenue Growth", "Market Share"]
    
    def test_create_report_run_missing_company_name(self, client: TestClient, auth_headers: dict):
        """Test validation error when company_name is missing."""
        response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "report_type": "full_report",
            },
        )
        
        assert response.status_code == 422
    
    def test_create_report_run_missing_report_type(self, client: TestClient, auth_headers: dict):
        """Test validation error when report_type is missing."""
        response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "Test Company",
            },
        )
        
        assert response.status_code == 422
    
    def test_create_report_run_invalid_report_type(self, client: TestClient, auth_headers: dict):
        """Test validation error for invalid report_type."""
        response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "Test Company",
                "report_type": "invalid_type",
            },
        )
        
        assert response.status_code == 422
    
    def test_create_report_run_unauthorized(self, client: TestClient):
        """Test that unauthenticated requests are rejected."""
        response = client.post(
            "/api/report-runs",
            json={
                "company_name": "Test Company",
                "report_type": "full_report",
            },
        )
        
        assert response.status_code == 401


class TestListReportRuns:
    def test_list_report_runs_empty(self, client: TestClient, auth_headers: dict):
        """Test listing when no report runs exist."""
        response = client.get("/api/report-runs", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["items"] == []
        assert data["total"] == 0
        assert data["limit"] == 20
        assert data["offset"] == 0
    
    def test_list_report_runs_with_data(self, client: TestClient, auth_headers: dict):
        """Test listing with existing report runs."""
        for i in range(3):
            client.post(
                "/api/report-runs",
                headers=auth_headers,
                json={
                    "company_name": f"Company {i}",
                    "report_type": "full_report",
                },
            )
        
        response = client.get("/api/report-runs", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 3
        assert len(data["items"]) == 3
    
    def test_list_report_runs_filter_by_status(self, client: TestClient, auth_headers: dict):
        """Test filtering by status."""
        client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "Queued Company",
                "report_type": "full_report",
            },
        )
        
        create_response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "To Cancel",
                "report_type": "executive_brief",
            },
        )
        report_id = create_response.json()["id"]
        client.post(f"/api/report-runs/{report_id}/cancel", headers=auth_headers)
        
        queued_response = client.get("/api/report-runs?status=queued", headers=auth_headers)
        assert queued_response.status_code == 200
        assert queued_response.json()["total"] == 1
        
        cancelled_response = client.get("/api/report-runs?status=cancelled", headers=auth_headers)
        assert cancelled_response.status_code == 200
        assert cancelled_response.json()["total"] == 1
    
    def test_list_report_runs_pagination(self, client: TestClient, auth_headers: dict):
        """Test pagination parameters."""
        for i in range(25):
            client.post(
                "/api/report-runs",
                headers=auth_headers,
                json={
                    "company_name": f"Company {i:02d}",
                    "report_type": "executive_brief",
                },
            )
        
        response = client.get("/api/report-runs?limit=10&offset=5", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 25
        assert len(data["items"]) == 10
        assert data["limit"] == 10
        assert data["offset"] == 5
    
    def test_list_report_runs_unauthorized(self, client: TestClient):
        """Test that unauthenticated listing is rejected."""
        response = client.get("/api/report-runs")
        assert response.status_code == 401


class TestGetReportRun:
    def test_get_report_run_success(self, client: TestClient, auth_headers: dict):
        """Test getting a single report run."""
        create_response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "Get Test Company",
                "report_type": "full_report",
            },
        )
        report_id = create_response.json()["id"]
        
        response = client.get(f"/api/report-runs/{report_id}", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == report_id
        assert data["company"]["company_name"] == "Get Test Company"
    
    def test_get_report_run_not_found(self, client: TestClient, auth_headers: dict):
        """Test getting a nonexistent report run."""
        import uuid
        
        fake_id = str(uuid.uuid4())
        response = client.get(f"/api/report-runs/{fake_id}", headers=auth_headers)
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
    
    def test_get_report_run_invalid_uuid(self, client: TestClient, auth_headers: dict):
        """Test getting with invalid UUID format."""
        response = client.get("/api/report-runs/invalid-uuid", headers=auth_headers)
        
        assert response.status_code == 422


class TestCancelReportRun:
    def test_cancel_report_run_success(self, client: TestClient, auth_headers: dict):
        """Test successful cancellation of a queued report run."""
        create_response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "Cancel Test Company",
                "report_type": "full_report",
            },
        )
        report_id = create_response.json()["id"]
        
        response = client.post(f"/api/report-runs/{report_id}/cancel", headers=auth_headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == report_id
        assert data["status"] == "cancelled"
        assert data["cancelled_at"] is not None
    
    def test_cancel_already_cancelled_report_run(self, client: TestClient, auth_headers: dict):
        """Test that cancelling an already cancelled run returns 409."""
        create_response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "Double Cancel Test",
                "report_type": "full_report",
            },
        )
        report_id = create_response.json()["id"]
        
        first_cancel = client.post(f"/api/report-runs/{report_id}/cancel", headers=auth_headers)
        assert first_cancel.status_code == 200
        
        second_cancel = client.post(f"/api/report-runs/{report_id}/cancel", headers=auth_headers)
        assert second_cancel.status_code == 409
        assert "not cancellable" in second_cancel.json()["detail"].lower()
    
    def test_cancel_report_run_not_found(self, client: TestClient, auth_headers: dict):
        """Test cancelling a nonexistent report run."""
        import uuid
        
        fake_id = str(uuid.uuid4())
        response = client.post(f"/api/report-runs/{fake_id}/cancel", headers=auth_headers)
        
        assert response.status_code == 404
    
    def test_cancel_creates_audit_event(self, client: TestClient, auth_headers: dict, db: Session):
        """Test that cancellation creates an audit event."""
        from app.models.audit_event import AuditEvent
        
        create_response = client.post(
            "/api/report-runs",
            headers=auth_headers,
            json={
                "company_name": "Audit Test Company",
                "report_type": "full_report",
            },
        )
        report_id = create_response.json()["id"]
        
        client.post(f"/api/report-runs/{report_id}/cancel", headers=auth_headers)
        
        import uuid
        audit_events = (
            db.query(AuditEvent)
            .filter(AuditEvent.report_run_id == uuid.UUID(report_id))
            .all()
        )
        
        event_types = [e.event_type for e in audit_events]
        assert "request_created" in event_types
        assert "request_cancelled" in event_types
