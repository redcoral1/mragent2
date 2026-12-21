import hashlib
from datetime import datetime, timedelta
from unittest.mock import patch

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


class TestSignup:
    def test_signup_creates_user_with_bcrypt_hash(self, client: TestClient, db: Session):
        """AC-1: A valid signup creates a user record with a bcrypt-hashed password."""
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "test@example.com",
                "password": "validpassword123",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["email"] == "test@example.com"
        assert data["role"] == "user"
        assert "created_at" in data
        
        user = db.query(User).filter(User.email == "test@example.com").first()
        assert user is not None
        assert user.password_hash != "validpassword123"
        assert user.password_hash.startswith("$2b$")
    
    def test_signup_response_no_plaintext_password(self, client: TestClient):
        """AC-1: The response does not contain the plaintext password."""
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "test2@example.com",
                "password": "validpassword123",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert "password" not in data
        assert "password_hash" not in data
    
    def test_signup_duplicate_email_returns_409(self, client: TestClient):
        """Signup with existing email returns 409 Conflict."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "duplicate@example.com",
                "password": "validpassword123",
            },
        )
        
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "duplicate@example.com",
                "password": "anotherpassword123",
            },
        )
        
        assert response.status_code == 409
        assert "already registered" in response.json()["detail"].lower()
    
    def test_signup_invalid_email_returns_422(self, client: TestClient):
        """Signup with invalid email returns 422."""
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "invalid-email",
                "password": "validpassword123",
            },
        )
        
        assert response.status_code == 422
    
    def test_signup_short_password_returns_422(self, client: TestClient):
        """Signup with short password returns 422."""
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "shortpw@example.com",
                "password": "short",
            },
        )
        
        assert response.status_code == 422


class TestLogin:
    def test_login_success_issues_jwt(self, client: TestClient, db: Session):
        """AC-2: Successful login issues a short-lived JWT access token."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "login@example.com",
                "password": "validpassword123",
            },
        )
        
        response = client.post(
            "/api/auth/login",
            json={
                "email": "login@example.com",
                "password": "validpassword123",
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["expires_in"] == settings.access_token_expire_minutes * 60
    
    def test_login_sets_refresh_token_cookie(self, client: TestClient):
        """Login sets an HttpOnly refresh token cookie."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "cookie@example.com",
                "password": "validpassword123",
            },
        )
        
        response = client.post(
            "/api/auth/login",
            json={
                "email": "cookie@example.com",
                "password": "validpassword123",
            },
        )
        
        assert response.status_code == 200
        cookies = response.cookies
        assert "refresh_token" in cookies
    
    def test_login_invalid_credentials_rejected(self, client: TestClient):
        """AC-2: Invalid credentials are rejected without issuing tokens."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "invalid@example.com",
                "password": "validpassword123",
            },
        )
        
        response = client.post(
            "/api/auth/login",
            json={
                "email": "invalid@example.com",
                "password": "wrongpassword",
            },
        )
        
        assert response.status_code == 401
        assert "access_token" not in response.json()
    
    def test_login_nonexistent_user_rejected(self, client: TestClient):
        """Login with nonexistent user returns 401."""
        response = client.post(
            "/api/auth/login",
            json={
                "email": "nonexistent@example.com",
                "password": "validpassword123",
            },
        )
        
        assert response.status_code == 401


class TestRefreshToken:
    def test_login_stores_only_token_hash(self, client: TestClient, db: Session):
        """AC-4: Login stores only a SHA-256 hash of the refresh token."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "hash@example.com",
                "password": "validpassword123",
            },
        )
        
        response = client.post(
            "/api/auth/login",
            json={
                "email": "hash@example.com",
                "password": "validpassword123",
            },
        )
        
        assert response.status_code == 200
        
        user = db.query(User).filter(User.email == "hash@example.com").first()
        refresh_tokens = db.query(RefreshToken).filter(RefreshToken.user_id == user.id).all()
        
        assert len(refresh_tokens) == 1
        stored_token = refresh_tokens[0]
        assert stored_token.token_hash != response.cookies.get("refresh_token")
        assert len(stored_token.token_hash) == 64
        assert stored_token.revoked_at is None
        assert stored_token.expires_at is not None
    
    def test_refresh_rotates_token(self, client: TestClient, db: Session):
        """AC-5: A successful refresh invalidates the prior token and issues a different one."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "rotate@example.com",
                "password": "validpassword123",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "rotate@example.com",
                "password": "validpassword123",
            },
        )
        
        old_refresh_token = login_response.cookies.get("refresh_token")
        
        refresh_response = client.post(
            "/api/auth/refresh",
            cookies={"refresh_token": old_refresh_token},
        )
        
        assert refresh_response.status_code == 200
        new_refresh_token = refresh_response.cookies.get("refresh_token")
        
        assert new_refresh_token != old_refresh_token
        
        user = db.query(User).filter(User.email == "rotate@example.com").first()
        old_token_record = (
            db.query(RefreshToken)
            .filter(RefreshToken.token_hash == hash_token(old_refresh_token))
            .first()
        )
        assert old_token_record.revoked_at is not None
    
    def test_reuse_of_revoked_token_rejected(self, client: TestClient):
        """AC-5: Reuse of the prior token is rejected."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "reuse@example.com",
                "password": "validpassword123",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "reuse@example.com",
                "password": "validpassword123",
            },
        )
        
        old_refresh_token = login_response.cookies.get("refresh_token")
        
        client.post(
            "/api/auth/refresh",
            cookies={"refresh_token": old_refresh_token},
        )
        
        reuse_response = client.post(
            "/api/auth/refresh",
            cookies={"refresh_token": old_refresh_token},
        )
        
        assert reuse_response.status_code == 401
    
    def test_logout_revokes_refresh_token(self, client: TestClient, db: Session):
        """AC-5: Logout revokes the active refresh token."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "logout@example.com",
                "password": "validpassword123",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "logout@example.com",
                "password": "validpassword123",
            },
        )
        
        refresh_token = login_response.cookies.get("refresh_token")
        
        logout_response = client.post(
            "/api/auth/logout",
            cookies={"refresh_token": refresh_token},
        )
        
        assert logout_response.status_code == 204
        
        token_record = (
            db.query(RefreshToken)
            .filter(RefreshToken.token_hash == hash_token(refresh_token))
            .first()
        )
        assert token_record.revoked_at is not None


class TestPasswordReset:
    def test_reset_request_same_response_for_existing_and_nonexistent(self, client: TestClient):
        """AC-6: Password-reset requests for existing and nonexistent accounts return the same response."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "existing@example.com",
                "password": "validpassword123",
            },
        )
        
        existing_response = client.post(
            "/api/auth/password-reset/request",
            json={"email": "existing@example.com"},
        )
        
        nonexistent_response = client.post(
            "/api/auth/password-reset/request",
            json={"email": "nonexistent@example.com"},
        )
        
        assert existing_response.status_code == 200
        assert nonexistent_response.status_code == 200
        assert existing_response.json() == nonexistent_response.json()
        assert "reset instructions" in existing_response.json()["message"]
    
    def test_reset_token_stored_as_hash(self, client: TestClient, db: Session):
        """AC-7: A reset token is stored only as a hash."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "reset-hash@example.com",
                "password": "validpassword123",
            },
        )
        
        client.post(
            "/api/auth/password-reset/request",
            json={"email": "reset-hash@example.com"},
        )
        
        user = db.query(User).filter(User.email == "reset-hash@example.com").first()
        reset_tokens = db.query(PasswordResetToken).filter(
            PasswordResetToken.user_id == user.id
        ).all()
        
        assert len(reset_tokens) >= 1
        for token in reset_tokens:
            assert len(token.token_hash) == 64
            assert token.used_at is None
    
    def test_reset_token_single_use(self, client: TestClient, db: Session):
        """AC-7: A reset token can successfully reset a password only once."""
        from app.services.password_reset import create_password_reset_token
        
        client.post(
            "/api/auth/signup",
            json={
                "email": "single-use@example.com",
                "password": "validpassword123",
            },
        )
        
        user = db.query(User).filter(User.email == "single-use@example.com").first()
        raw_token = create_password_reset_token(db, user)
        
        first_reset = client.post(
            "/api/auth/password-reset/confirm",
            json={
                "token": raw_token,
                "new_password": "newvalidpassword123",
            },
        )
        
        assert first_reset.status_code == 200
        assert "Password reset completed" in first_reset.json()["message"]
        
        second_reset = client.post(
            "/api/auth/password-reset/confirm",
            json={
                "token": raw_token,
                "new_password": "anotherpassword123",
            },
        )
        
        assert second_reset.status_code == 400
    
    def test_reset_token_expires(self, client: TestClient, db: Session):
        """AC-7: A reset token expires according to its expiry field."""
        from app.services.password_reset import create_password_reset_token, hash_token
        
        client.post(
            "/api/auth/signup",
            json={
                "email": "expired@example.com",
                "password": "validpassword123",
            },
        )
        
        user = db.query(User).filter(User.email == "expired@example.com").first()
        raw_token = create_password_reset_token(db, user)
        
        token_record = (
            db.query(PasswordResetToken)
            .filter(PasswordResetToken.token_hash == hash_token(raw_token))
            .first()
        )
        token_record.expires_at = datetime.utcnow() - timedelta(hours=1)
        db.commit()
        
        response = client.post(
            "/api/auth/password-reset/confirm",
            json={
                "token": raw_token,
                "new_password": "newvalidpassword123",
            },
        )
        
        assert response.status_code == 400
        assert "Invalid, expired" in response.json()["detail"]


class TestAuthorization:
    def test_protected_route_without_token_returns_401(self, client: TestClient):
        """AC-3: A protected request without a Bearer token returns 401."""
        response = client.get("/api/report-runs")
        
        assert response.status_code == 401
    
    def test_protected_route_with_invalid_token_returns_401(self, client: TestClient):
        """AC-3: A protected request with an invalid token returns 401."""
        response = client.get(
            "/api/report-runs",
            headers={"Authorization": "Bearer invalid_token"},
        )
        
        assert response.status_code == 401
    
    def test_protected_route_with_valid_token_succeeds(self, client: TestClient):
        """AC-3: A valid token can access the protected route."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "auth@example.com",
                "password": "validpassword123",
            },
        )
        
        login_response = client.post(
            "/api/auth/login",
            json={
                "email": "auth@example.com",
                "password": "validpassword123",
            },
        )
        
        access_token = login_response.json()["access_token"]
        
        response = client.get(
            "/api/report-runs",
            headers={"Authorization": f"Bearer {access_token}"},
        )
        
        assert response.status_code == 200
