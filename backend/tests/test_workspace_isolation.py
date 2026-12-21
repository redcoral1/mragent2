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


def create_user_and_login(client: TestClient, email: str, password: str = "password12345") -> tuple[dict, str]:
    """Helper to create a user and return auth headers and user ID."""
    signup_response = client.post(
        "/api/auth/signup",
        json={"email": email, "password": password},
    )
    assert signup_response.status_code == 201
    user_id = signup_response.json()["id"]
    
    login_response = client.post(
        "/api/auth/login",
        json={"email": email, "password": password},
    )
    assert login_response.status_code == 200
    access_token = login_response.json()["access_token"]
    
    return {"Authorization": f"Bearer {access_token}"}, user_id


class TestWorkspaceIsolation:
    """Test that users cannot access each other's data (FR-20)."""
    
    def test_user_cannot_list_other_users_report_runs(self, client: TestClient):
        """Test that listing only returns the authenticated user's report runs."""
        headers1, user1_id = create_user_and_login(client, "user1@isolation.com")
        headers2, user2_id = create_user_and_login(client, "user2@isolation.com")
        
        for i in range(3):
            client.post(
                "/api/report-runs",
                headers=headers1,
                json={
                    "company_name": f"User1 Company {i}",
                    "report_type": "full_report",
                },
            )
        
        for i in range(2):
            client.post(
                "/api/report-runs",
                headers=headers2,
                json={
                    "company_name": f"User2 Company {i}",
                    "report_type": "executive_brief",
                },
            )
        
        list1_response = client.get("/api/report-runs", headers=headers1)
        assert list1_response.status_code == 200
        data1 = list1_response.json()
        assert data1["total"] == 3
        for item in data1["items"]:
            assert "User1" in item["company"]["company_name"]
        
        list2_response = client.get("/api/report-runs", headers=headers2)
        assert list2_response.status_code == 200
        data2 = list2_response.json()
        assert data2["total"] == 2
        for item in data2["items"]:
            assert "User2" in item["company"]["company_name"]
    
    def test_user_cannot_get_other_users_report_run(self, client: TestClient):
        """Test that a user cannot access another user's report run by ID."""
        headers1, user1_id = create_user_and_login(client, "owner@isolation.com")
        headers2, user2_id = create_user_and_login(client, "intruder@isolation.com")
        
        create_response = client.post(
            "/api/report-runs",
            headers=headers1,
            json={
                "company_name": "Owner's Secret Company",
                "report_type": "full_report",
            },
        )
        assert create_response.status_code == 201
        report_id = create_response.json()["id"]
        
        get_response = client.get(
            f"/api/report-runs/{report_id}",
            headers=headers2,
        )
        
        assert get_response.status_code == 404
        assert "not found" in get_response.json()["detail"].lower()
    
    def test_user_cannot_cancel_other_users_report_run(self, client: TestClient):
        """Test that a user cannot cancel another user's report run."""
        headers1, user1_id = create_user_and_login(client, "owner2@isolation.com")
        headers2, user2_id = create_user_and_login(client, "intruder2@isolation.com")
        
        create_response = client.post(
            "/api/report-runs",
            headers=headers1,
            json={
                "company_name": "Owner's Important Research",
                "report_type": "full_report",
            },
        )
        assert create_response.status_code == 201
        report_id = create_response.json()["id"]
        
        cancel_response = client.post(
            f"/api/report-runs/{report_id}/cancel",
            headers=headers2,
        )
        
        assert cancel_response.status_code == 404
        assert "not found" in cancel_response.json()["detail"].lower()
        
        get_response = client.get(
            f"/api/report-runs/{report_id}",
            headers=headers1,
        )
        assert get_response.status_code == 200
        assert get_response.json()["status"] == "queued"
    
    def test_user_cannot_modify_other_users_report_run_via_db(self, client: TestClient, db: Session):
        """Test that direct DB queries respect user isolation."""
        headers1, user1_id = create_user_and_login(client, "dbowner@isolation.com")
        headers2, user2_id = create_user_and_login(client, "dbintruder@isolation.com")
        
        create_response = client.post(
            "/api/report-runs",
            headers=headers1,
            json={
                "company_name": "DB Isolation Test",
                "report_type": "full_report",
            },
        )
        report_id = create_response.json()["id"]
        
        import uuid
        report_run = db.query(ReportRun).filter(
            ReportRun.id == uuid.UUID(report_id),
            ReportRun.user_id == uuid.UUID(user2_id),
        ).first()
        
        assert report_run is None
        
        report_run = db.query(ReportRun).filter(
            ReportRun.id == uuid.UUID(report_id),
            ReportRun.user_id == uuid.UUID(user1_id),
        ).first()
        
        assert report_run is not None
        assert report_run.user_id == uuid.UUID(user1_id)
    
    def test_multiple_users_same_company_name_isolated(self, client: TestClient):
        """Test that multiple users can create report runs for the same company name."""
        headers1, user1_id = create_user_and_login(client, "user1@samecompany.com")
        headers2, user2_id = create_user_and_login(client, "user2@samecompany.com")
        
        create1_response = client.post(
            "/api/report-runs",
            headers=headers1,
            json={
                "company_name": "Acme Corporation",
                "report_type": "full_report",
            },
        )
        assert create1_response.status_code == 201
        report1_id = create1_response.json()["id"]
        
        create2_response = client.post(
            "/api/report-runs",
            headers=headers2,
            json={
                "company_name": "Acme Corporation",
                "report_type": "executive_brief",
            },
        )
        assert create2_response.status_code == 201
        report2_id = create2_response.json()["id"]
        
        assert report1_id != report2_id
        
        get1_response = client.get(f"/api/report-runs/{report1_id}", headers=headers1)
        assert get1_response.status_code == 200
        assert get1_response.json()["report_type"] == "full_report"
        
        get2_response = client.get(f"/api/report-runs/{report2_id}", headers=headers2)
        assert get2_response.status_code == 200
        assert get2_response.json()["report_type"] == "executive_brief"
        
        cross_get_response = client.get(f"/api/report-runs/{report1_id}", headers=headers2)
        assert cross_get_response.status_code == 404
    
    def test_user_delete_cascades_to_report_runs(self, client: TestClient, db: Session):
        """Test that deleting a user cascades to their report runs."""
        import uuid
        from app.models.company_profile import CompanyProfile
        
        headers, user_id = create_user_and_login(client, "tobedeleted@isolation.com")
        
        create_response = client.post(
            "/api/report-runs",
            headers=headers,
            json={
                "company_name": "Will Be Deleted",
                "report_type": "full_report",
            },
        )
        assert create_response.status_code == 201
        report_id = create_response.json()["id"]
        
        user = db.query(User).filter(User.id == uuid.UUID(user_id)).first()
        assert user is not None
        
        report_count_before = db.query(ReportRun).filter(
            ReportRun.user_id == uuid.UUID(user_id)
        ).count()
        assert report_count_before == 1
        
        db.delete(user)
        db.commit()
        
        report_count_after = db.query(ReportRun).filter(
            ReportRun.user_id == uuid.UUID(user_id)
        ).count()
        assert report_count_after == 0
    
    def test_status_filter_is_user_scoped(self, client: TestClient):
        """Test that status filtering is scoped to the authenticated user."""
        headers1, user1_id = create_user_and_login(client, "filter1@isolation.com")
        headers2, user2_id = create_user_and_login(client, "filter2@isolation.com")
        
        client.post(
            "/api/report-runs",
            headers=headers1,
            json={"company_name": "User1 Queued", "report_type": "full_report"},
        )
        
        create2_response = client.post(
            "/api/report-runs",
            headers=headers2,
            json={"company_name": "User2 To Cancel", "report_type": "full_report"},
        )
        report2_id = create2_response.json()["id"]
        client.post(f"/api/report-runs/{report2_id}/cancel", headers=headers2)
        
        user1_queued = client.get("/api/report-runs?status=queued", headers=headers1)
        assert user1_queued.status_code == 200
        assert user1_queued.json()["total"] == 1
        
        user1_cancelled = client.get("/api/report-runs?status=cancelled", headers=headers1)
        assert user1_cancelled.json()["total"] == 0
        
        user2_queued = client.get("/api/report-runs?status=queued", headers=headers2)
        assert user2_queued.json()["total"] == 0
        
        user2_cancelled = client.get("/api/report-runs?status=cancelled", headers=headers2)
        assert user2_cancelled.json()["total"] == 1
    
    def test_pagination_is_user_scoped(self, client: TestClient):
        """Test that pagination is scoped to the authenticated user."""
        headers1, user1_id = create_user_and_login(client, "page1@isolation.com")
        headers2, user2_id = create_user_and_login(client, "page2@isolation.com")
        
        for i in range(15):
            client.post(
                "/api/report-runs",
                headers=headers1,
                json={"company_name": f"User1 Company {i}", "report_type": "full_report"},
            )
        
        for i in range(5):
            client.post(
                "/api/report-runs",
                headers=headers2,
                json={"company_name": f"User2 Company {i}", "report_type": "executive_brief"},
            )
        
        user1_list = client.get("/api/report-runs", headers=headers1)
        assert user1_list.json()["total"] == 15
        
        user2_list = client.get("/api/report-runs", headers=headers2)
        assert user2_list.json()["total"] == 5
        
        user1_page = client.get("/api/report-runs?limit=5&offset=10", headers=headers1)
        assert user1_page.status_code == 200
        assert user1_page.json()["total"] == 15
        assert len(user1_page.json()["items"]) == 5
        assert user1_page.json()["offset"] == 10
