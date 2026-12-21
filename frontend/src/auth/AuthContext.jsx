import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";
import {
  login as loginRequest,
  logout as logoutRequest,
  refreshSession,
  setAccessToken,
  setUnauthorizedHandler,
} from "../services/api.js";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [accessToken, setContextAccessToken] = useState(null);
  const [status, setStatus] = useState("checking");

  const clearSession = useCallback(() => {
    setAccessToken(null);
    setContextAccessToken(null);
    setStatus("anonymous");
  }, []);

  const restoreSession = useCallback(async () => {
    setStatus("checking");
    try {
      const token = await refreshSession();
      if (!token) throw new Error("Session refresh did not return an access token.");
      setContextAccessToken(token);
      setStatus("authenticated");
      return token;
    } catch (error) {
      clearSession();
      throw error;
    }
  }, [clearSession]);

  const signIn = useCallback(async (credentials) => {
    const result = await loginRequest(credentials);
    if (!result?.access_token) throw new Error("Sign in did not return an access token.");
    setContextAccessToken(result.access_token);
    setStatus("authenticated");
    return result;
  }, []);

  const signOut = useCallback(async () => {
    try {
      await logoutRequest();
    } finally {
      clearSession();
    }
  }, [clearSession]);

  useEffect(() => {
    setUnauthorizedHandler(clearSession);
    restoreSession().catch(() => {});
    return () => setUnauthorizedHandler(null);
  }, [clearSession, restoreSession]);

  const value = useMemo(() => ({
    accessToken,
    status,
    isAuthenticated: status === "authenticated" && Boolean(accessToken),
    signIn,
    signOut,
    restoreSession,
  }), [accessToken, status, signIn, signOut, restoreSession]);

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) throw new Error("useAuth must be used within an AuthProvider.");
  return context;
}
