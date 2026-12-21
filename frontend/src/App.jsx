import { Navigate, NavLink, Route, Routes, useNavigate } from "react-router-dom";
import { useAuth } from "./auth/AuthContext.jsx";
import ProtectedRoute from "./auth/ProtectedRoute.jsx";
import LoginPage from "./pages/LoginPage.jsx";
import PasswordResetPage from "./pages/PasswordResetPage.jsx";
import ResearchWorkspacePage from "./pages/ResearchWorkspacePage.jsx";
import SignupPage from "./pages/SignupPage.jsx";

function AppHeader() {
  const { isAuthenticated, signOut } = useAuth();
  const navigate = useNavigate();

  const handleSignOut = async () => {
    try {
      await signOut();
    } finally {
      navigate("/login", { replace: true });
    }
  };

  return (
    <header className="app-header">
      <div className="header-inner">
        <NavLink className="brand" to="/" aria-label="MRAgent2 home">
          <svg className="brand-mark" viewBox="0 0 32 32" role="img" aria-label="">
            <rect x="1" y="1" width="30" height="30" rx="8" />
            <path d="M8 22V10h3.2l4.8 6.1 4.8-6.1H24v12h-3.2v-7l-4.8 5.8L11.2 15v7H8Z" />
          </svg>
          <span className="brand-name">MRAgent2</span>
        </NavLink>

        <nav className="app-nav" aria-label="Primary navigation">
          <NavLink
            className={({ isActive }) => isActive ? "nav-link nav-link--active" : "nav-link"}
            to="/workspace"
            aria-current={({ isActive }) => isActive ? "page" : undefined}
          >
            Workspace
          </NavLink>
          {!isAuthenticated ? (
            <>
              <NavLink
                className={({ isActive }) => isActive ? "nav-link nav-link--active" : "nav-link"}
                to="/login"
              >
                Sign in
              </NavLink>
              <NavLink
                className={({ isActive }) => isActive ? "nav-link nav-link--active" : "nav-link"}
                to="/signup"
              >
                Create account
              </NavLink>
            </>
          ) : (
            <button className="nav-link nav-logout" type="button" onClick={handleSignOut} data-testid="sign-out">
              Sign out
            </button>
          )}
        </nav>
      </div>
    </header>
  );
}

export default function App() {
  return (
    <div className="app-shell">
      <AppHeader />
      <main className="main-content">
        <Routes>
          <Route path="/" element={<Navigate to="/workspace" replace />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/signup" element={<SignupPage />} />
          <Route path="/password-reset" element={<PasswordResetPage />} />
          <Route
            path="/workspace"
            element={
              <ProtectedRoute>
                <ResearchWorkspacePage />
              </ProtectedRoute>
            }
          />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
    </div>
  );
}
