import hashlib
from datetime import datetime, timedelta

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

from app.config import settings
from app.database import Base, engine, SessionLocal
from app.main import app
from app.models.password_reset_token import PasswordResetToken
from app.models.refresh_token import RefreshToken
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


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


class TestCompleteAuthJourney:
    """Test complete user authentication journeys from signup to logout."""
    
    def test_complete_signup_to_login_journey(self, client: TestClient, db: Session):
        """Test the complete journey: signup -> login -> access protected route."""
        signup_response = client.post(
            "/api/auth/signup",
            json={
                "email": "journey@example.com",
                "password": "validpassword123",
            },
        )
        
        assert signup_response.status_code == 201
        user_data = signup_response.json()
        assert user_data["email"] == "journey@example.com"
        assert user_data["role"] == "user"
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "journey@example.com",
                "password": "validpassword123",
            },
        )
        
        assert login_response.status_code == 200
        login_data = login_response.json()
        access_token = login_data["access_token"]
        refresh_token = login_response.cookies.get("refresh_token")
        
        assert access_token is not None
        assert refresh_token is not None
        
        protected_response = client.get(
            "/api/report-runs",
            headers={"Authorization": f"Bearer {access_token}"},
        )
        
        assert protected_response.status_code == 200
        assert protected_response.json()["items"] == []
    
    def test_complete_login_refresh_logout_journey(self, client: TestClient, db: Session):
        """Test the complete journey: login -> refresh -> logout."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "refresh-journey@example.com",
                "password": "validpassword123",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "refresh-journey@example.com",
                "password": "validpassword123",
            },
        )
        
        assert login_response.status_code == 200
        old_access_token = login_response.json()["access_token"]
        old_refresh_token = login_response.cookies.get("refresh_token")
        
        refresh_response = client.post(
            "/api/auth/refresh",
            cookies={"refresh_token": old_refresh_token},
        )
        
        assert refresh_response.status_code == 200
        new_access_token = refresh_response.json()["access_token"]
        new_refresh_token = refresh_response.cookies.get("refresh_token")
        
        assert new_access_token != old_access_token
        assert new_refresh_token != old_refresh_token
        
        logout_response = client.post(
            "/api/auth/logout",
            cookies={"refresh_token": new_refresh_token},
        )
        
        assert logout_response.status_code == 204
        
        reuse_refresh_response = client.post(
            "/api/auth/refresh",
            cookies={"refresh_token": new_refresh_token},
        )
        
        assert reuse_refresh_response.status_code == 401
    
    def test_complete_password_reset_journey(self, client: TestClient, db: Session):
        """Test the complete journey: signup -> request reset -> confirm reset -> login with new password."""
        from app.services.password_reset import create_password_reset_token
        
        client.post(
            "/api/auth/signup",
            json={
                "email": "reset-journey@example.com",
                "password": "oldpassword123",
            },
        )
        
        reset_request_response = client.post(
            "/api/auth/password-reset/request",
            json={"email": "reset-journey@example.com"},
        )
        
        assert reset_request_response.status_code == 200
        
        user = db.query(User).filter(User.email == "reset-journey@example.com").first()
        raw_token = create_password_reset_token(db, user)
        
        reset_confirm_response = client.post(
            "/api/auth/password-reset/confirm",
            json={
                "token": raw_token,
                "new_password": "newpassword123",
            },
        )
        
        assert reset_confirm_response.status_code == 200
        
        old_login_response = client.post(
            "/api/auth/login",
            json={
                "email": "reset-journey@example.com",
                "password": "oldpassword123",
            },
        )
        
        assert old_login_response.status_code == 401
        
        new_login_response = client.post(
            "/api/auth/login",
            json={
                "email": "reset-journey@example.com",
                "password": "newpassword123",
            },
        )
        
        assert new_login_response.status_code == 200
    
    def test_password_reset_revokes_all_refresh_tokens(self, client: TestClient, db: Session):
        """Test that password reset revokes all existing refresh tokens."""
        from app.services.password_reset import create_password_reset_token
        
        client.post(
            "/api/auth/signup",
            json={
                "email": "revoke-tokens@example.com",
                "password": "oldpassword123",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "revoke-tokens@example.com",
                "password": "oldpassword123",
            },
        )
        
        assert login_response.status_code == 200
        refresh_token = login_response.cookies.get("refresh_token")
        
        user = db.query(User).filter(User.email == "revoke-tokens@example.com").first()
        raw_token = create_password_reset_token(db, user)
        
        reset_response = client.post(
            "/api/auth/password-reset/confirm",
            json={
                "token": raw_token,
                "new_password": "newpassword123",
            },
        )
        
        assert reset_response.status_code == 200
        
        refresh_response = client.post(
            "/api/auth/refresh",
            cookies={"refresh_token": refresh_token},
        )
        
        assert refresh_response.status_code == 401


class TestSecurityBoundaries:
    """Test security boundaries and attack prevention."""
    
    def test_cannot_access_other_users_data(self, client: TestClient, db: Session):
        """Test that a user cannot access another user's data."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "user1@example.com",
                "password": "password12345",
            },
        )
        client.post(
            "/api/auth/signup",
            json={
                "email": "user2@example.com",
                "password": "password12345",
            },
        )
        
        login1_response = client.post(
            "/api/auth/login",
            json={
                "email": "user1@example.com",
                "password": "password12345",
            },
        )
        login2_response = client.post(
            "/api/auth/login",
            json={
                "email": "user2@example.com",
                "password": "password12345",
            },
        )
        
        token1 = login1_response.json()["access_token"]
        token2 = login2_response.json()["access_token"]
        
        create_response = client.post(
            "/api/report-runs",
            headers={"Authorization": f"Bearer {token1}"},
            json={
                "company_name": "User1 Company",
                "report_type": "full_report",
            },
        )
        
        assert create_response.status_code == 201
        report_id = create_response.json()["id"]
        
        access_response = client.get(
            f"/api/report-runs/{report_id}",
            headers={"Authorization": f"Bearer {token2}"},
        )
        
        assert access_response.status_code == 404
    
    def test_expired_access_token_rejected(self, client: TestClient, db: Session):
        """Test that expired access tokens are rejected."""
        from jose import jwt
        
        client.post(
            "/api/auth/signup",
            json={
                "email": "expired-token@example.com",
                "password": "password12345",
            },
        )
        
        expired_token = jwt.encode(
            {
                "sub": str(db.query(User).filter(User.email == "expired-token@example.com").first().id),
                "exp": datetime.utcnow() - timedelta(hours=1),
                "type": "access",
            },
            settings.jwt_secret,
            algorithm=settings.jwt_algorithm,
        )
        
        response = client.get(
            "/api/report-runs",
            headers={"Authorization": f"Bearer {expired_token}"},
        )
        
        assert response.status_code == 401
    
    def test_token_without_type_claim_rejected(self, client: TestClient, db: Session):
        """Test that tokens without proper type claim are rejected."""
        from jose import jwt
        
        client.post(
            "/api/auth/signup",
            json={
                "email": "no-type@example.com",
                "password": "password12345",
            },
        )
        
        user = db.query(User).filter(User.email == "no-type@example.com").first()
        invalid_token = jwt.encode(
            {
                "sub": str(user.id),
                "exp": datetime.utcnow() + timedelta(hours=1),
            },
            settings.jwt_secret,
            algorithm=settings.jwt_algorithm,
        )
        
        response = client.get(
            "/api/report-runs",
            headers={"Authorization": f"Bearer {invalid_token}"},
        )
        
        assert response.status_code == 401
    
    def test_password_reset_nonexistent_email_no_enumeration(self, client: TestClient):
        """Test that password reset does not reveal account existence."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "exists@example.com",
                "password": "password12345",
            },
        )
        
        existing_response = client.post(
            "/api/auth/password-reset/request",
            json={"email": "exists@example.com"},
        )
        
        nonexistent_response = client.post(
            "/api/auth/password-reset/request",
            json={"email": "does-not-exist@example.com"},
        )
        
        assert existing_response.status_code == nonexistent_response.status_code
        assert existing_response.json() == nonexistent_response.json()
        assert existing_response.elapsed.total_seconds() - nonexistent_response.elapsed.total_seconds() < 0.5
