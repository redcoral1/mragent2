import { useEffect, useRef, useState } from "react";
import { Navigate, useLocation } from "react-router-dom";
import { useAuth } from "./AuthContext.jsx";

export default function ProtectedRoute({ children }) {
  const { isAuthenticated, status, restoreSession } = useAuth();
  const location = useLocation();
  const attemptedRestore = useRef(false);
  const [restoring, setRestoring] = useState(false);

  useEffect(() => {
    if (status !== "anonymous" || attemptedRestore.current) return;
    attemptedRestore.current = true;
    setRestoring(true);
    restoreSession().catch(() => {}).finally(() => setRestoring(false));
  }, [status, restoreSession]);

  if (status === "checking" || restoring) {
    return <p className="state-message" role="status" data-testid="auth-checking">Checking your session…</p>;
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace state={{ from: location }} />;
  }

  return children;
}
