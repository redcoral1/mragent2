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


class TestReportRunJourney:
    """Test complete report run journeys from creation to cancellation."""
    
    def test_complete_report_run_lifecycle(self, client: TestClient, db: Session):
        """Test the complete journey: create -> list -> get -> cancel."""
        signup_response = client.post(
            "/api/auth/signup",
            json={
                "email": "lifecycle@example.com",
                "password": "password12345",
            },
        )
        assert signup_response.status_code == 201
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "lifecycle@example.com",
                "password": "password12345",
            },
        )
        assert login_response.status_code == 200
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}
        
        create_response = client.post(
            "/api/report-runs",
            headers=headers,
            json={
                "company_name": "Test Company",
                "ticker": "TEST",
                "country": "United States",
                "website": "https://testcompany.com",
                "sector": "Technology",
                "reporting_period": "FY2024",
                "report_type": "full_report",
                "as_of_date": "2024-12-31",
                "time_horizon": "3 years",
                "focus_areas": ["Financial Performance", "Market Position"],
            },
        )
        
        assert create_response.status_code == 201
        report_data = create_response.json()
        report_id = report_data["id"]
        
        assert report_data["company"]["company_name"] == "Test Company"
        assert report_data["company"]["ticker"] == "TEST"
        assert report_data["report_type"] == "full_report"
        assert report_data["status"] == "queued"
        assert report_data["focus_areas"] == ["Financial Performance", "Market Position"]
        
        list_response = client.get("/api/report-runs", headers=headers)
        
        assert list_response.status_code == 200
        list_data = list_response.json()
        assert list_data["total"] == 1
        assert len(list_data["items"]) == 1
        assert list_data["items"][0]["id"] == report_id
        
        get_response = client.get(f"/api/report-runs/{report_id}", headers=headers)
        
        assert get_response.status_code == 200
        get_data = get_response.json()
        assert get_data["id"] == report_id
        assert get_data["status"] == "queued"
        
        cancel_response = client.post(f"/api/report-runs/{report_id}/cancel", headers=headers)
        
        assert cancel_response.status_code == 200
        cancel_data = cancel_response.json()
        assert cancel_data["status"] == "cancelled"
        assert cancel_data["cancelled_at"] is not None
        
        final_get_response = client.get(f"/api/report-runs/{report_id}", headers=headers)
        
        assert final_get_response.status_code == 200
        assert final_get_response.json()["status"] == "cancelled"
    
    def test_multiple_report_runs_with_filtering(self, client: TestClient, db: Session):
        """Test creating multiple report runs and filtering by status."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "multi@example.com",
                "password": "password12345",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "multi@example.com",
                "password": "password12345",
            },
        )
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}
        
        for i in range(3):
            create_response = client.post(
                "/api/report-runs",
                headers=headers,
                json={
                    "company_name": f"Company {i}",
                    "report_type": "executive_brief",
                },
            )
            assert create_response.status_code == 201
        
        list_all = client.get("/api/report-runs", headers=headers)
        assert list_all.status_code == 200
        assert list_all.json()["total"] == 3
        
        first_report_id = list_all.json()["items"][0]["id"]
        cancel_response = client.post(
            f"/api/report-runs/{first_report_id}/cancel",
            headers=headers,
        )
        assert cancel_response.status_code == 200
        
        list_queued = client.get("/api/report-runs?status=queued", headers=headers)
        assert list_queued.status_code == 200
        assert list_queued.json()["total"] == 2
        
        list_cancelled = client.get("/api/report-runs?status=cancelled", headers=headers)
        assert list_cancelled.status_code == 200
        assert list_cancelled.json()["total"] == 1
    
    def test_report_run_validation_errors(self, client: TestClient):
        """Test validation errors for report run creation."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "validation@example.com",
                "password": "password12345",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "validation@example.com",
                "password": "password12345",
            },
        )
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}
        
        missing_name_response = client.post(
            "/api/report-runs",
            headers=headers,
            json={
                "report_type": "full_report",
            },
        )
        assert missing_name_response.status_code == 422
        
        invalid_type_response = client.post(
            "/api/report-runs",
            headers=headers,
            json={
                "company_name": "Test",
                "report_type": "invalid_type",
            },
        )
        assert invalid_type_response.status_code == 422
        
        too_long_name_response = client.post(
            "/api/report-runs",
            headers=headers,
            json={
                "company_name": "A" * 300,
                "report_type": "full_report",
            },
        )
        assert too_long_name_response.status_code == 422
    
    def test_cancel_non_cancellable_report_run(self, client: TestClient, db: Session):
        """Test that cancelling an already cancelled report run returns 409."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "double-cancel@example.com",
                "password": "password12345",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "double-cancel@example.com",
                "password": "password12345",
            },
        )
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}
        
        create_response = client.post(
            "/api/report-runs",
            headers=headers,
            json={
                "company_name": "Cancel Test",
                "report_type": "full_report",
            },
        )
        report_id = create_response.json()["id"]
        
        first_cancel = client.post(f"/api/report-runs/{report_id}/cancel", headers=headers)
        assert first_cancel.status_code == 200
        
        second_cancel = client.post(f"/api/report-runs/{report_id}/cancel", headers=headers)
        assert second_cancel.status_code == 409
        assert "not cancellable" in second_cancel.json()["detail"].lower()
    
    def test_get_nonexistent_report_run(self, client: TestClient):
        """Test that getting a nonexistent report run returns 404."""
        import uuid
        
        client.post(
            "/api/auth/signup",
            json={
                "email": "nonexistent@example.com",
                "password": "password12345",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "nonexistent@example.com",
                "password": "password12345",
            },
        )
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}
        
        fake_id = str(uuid.uuid4())
        response = client.get(f"/api/report-runs/{fake_id}", headers=headers)
        
        assert response.status_code == 404
    
    def test_report_run_with_minimal_fields(self, client: TestClient):
        """Test creating a report run with only required fields."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "minimal@example.com",
                "password": "password12345",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "minimal@example.com",
                "password": "password12345",
            },
        )
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}
        
        create_response = client.post(
            "/api/report-runs",
            headers=headers,
            json={
                "company_name": "Minimal Company",
                "report_type": "executive_brief",
            },
        )
        
        assert create_response.status_code == 201
        data = create_response.json()
        assert data["company"]["company_name"] == "Minimal Company"
        assert data["report_type"] == "executive_brief"
        assert data["company"]["ticker"] is None
        assert data["company"]["country"] is None
        assert data["focus_areas"] == []
        assert data["as_of_date"] is None
        assert data["time_horizon"] is None
    
    def test_pagination_of_report_runs(self, client: TestClient):
        """Test pagination of report run listing."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "pagination@example.com",
                "password": "password12345",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "pagination@example.com",
                "password": "password12345",
            },
        )
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}
        
        for i in range(25):
            client.post(
                "/api/report-runs",
                headers=headers,
                json={
                    "company_name": f"Company {i:02d}",
                    "report_type": "executive_brief",
                },
            )
        
        first_page = client.get("/api/report-runs?limit=10&offset=0", headers=headers)
        assert first_page.status_code == 200
        first_data = first_page.json()
        assert first_data["total"] == 25
        assert len(first_data["items"]) == 10
        assert first_data["limit"] == 10
        assert first_data["offset"] == 0
        
        second_page = client.get("/api/report-runs?limit=10&offset=10", headers=headers)
        assert second_page.status_code == 200
        second_data = second_page.json()
        assert second_data["total"] == 25
        assert len(second_data["items"]) == 10
        assert second_data["offset"] == 10
        
        last_page = client.get("/api/report-runs?limit=10&offset=20", headers=headers)
        assert last_page.status_code == 200
        last_data = last_page.json()
        assert len(last_data["items"]) == 5
        
        first_page_ids = [item["id"] for item in first_data["items"]]
        second_page_ids = [item["id"] for item in second_data["items"]]
        assert len(set(first_page_ids) & set(second_page_ids)) == 0
