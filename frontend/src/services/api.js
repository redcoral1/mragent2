const API_BASE = "/api";

let accessToken = null;
let unauthorizedHandler = null;
let refreshPromise = null;

export class ApiError extends Error {
  constructor(message, status, detail) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.detail = detail;
  }
}

export function setAccessToken(token) {
  accessToken = token || null;
}

export function setUnauthorizedHandler(handler) {
  unauthorizedHandler = typeof handler === "function" ? handler : null;
}

function errorMessage(detail, fallback) {
  if (typeof detail === "string") return detail;
  if (Array.isArray(detail)) {
    return detail.map((item) => item?.msg).filter(Boolean).join(" ") || fallback;
  }
  return fallback;
}

async function readResponse(response) {
  if (response.status === 204) return null;

  let body = null;
  try {
    body = await response.json();
  } catch {
    body = null;
  }

  if (!response.ok) {
    const detail = body?.detail;
    throw new ApiError(
      errorMessage(detail, `Request failed (${response.status}).`),
      response.status,
      detail,
    );
  }

  return body;
}

async function send(path, options = {}, includeAuth = false) {
  const headers = new Headers(options.headers || {});
  if (options.body != null && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  if (includeAuth && accessToken) {
    headers.set("Authorization", `Bearer ${accessToken}`);
  }

  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
    credentials: "include",
  });
  return readResponse(response);
}

async function refreshAccessToken() {
  if (!refreshPromise) {
    refreshPromise = send("/auth/refresh", { method: "POST" })
      .then((result) => {
        setAccessToken(result?.access_token);
        if (!accessToken) throw new ApiError("Unable to refresh the session.", 401);
        return accessToken;
      })
      .finally(() => {
        refreshPromise = null;
      });
  }
  return refreshPromise;
}

async function request(path, options = {}, includeAuth = false, mayRefresh = true) {
  try {
    return await send(path, options, includeAuth);
  } catch (error) {
    if (!(error instanceof ApiError) || error.status !== 401 || !includeAuth || !mayRefresh) {
      throw error;
    }

    try {
      await refreshAccessToken();
      return await request(path, options, true, false);
    } catch (refreshError) {
      setAccessToken(null);
      if (unauthorizedHandler) unauthorizedHandler();
      if (refreshError instanceof ApiError && refreshError.status !== 401) throw refreshError;
      throw error;
    }
  }
}

function jsonBody(value) {
  return JSON.stringify(value);
}

export async function signup(payload) {
  return request("/auth/signup", { method: "POST", body: jsonBody(payload) });
}

export async function login(payload) {
  const result = await request("/auth/login", { method: "POST", body: jsonBody(payload) });
  setAccessToken(result?.access_token);
  return result;
}

export async function refreshSession() {
  return refreshAccessToken();
}

export async function logout() {
  try {
    return await request("/auth/logout", { method: "POST" });
  } finally {
    setAccessToken(null);
  }
}

export async function requestPasswordReset(payload) {
  return request("/auth/password-reset/request", { method: "POST", body: jsonBody(payload) });
}

export async function confirmPasswordReset(payload) {
  return request("/auth/password-reset/confirm", { method: "POST", body: jsonBody(payload) });
}

export async function getReportRuns({ status, limit = 20, offset = 0 } = {}) {
  const query = new URLSearchParams();
  if (status) query.set("status", status);
  query.set("limit", String(limit));
  query.set("offset", String(offset));
  return request(`/report-runs?${query.toString()}`, { method: "GET" }, true);
}

export async function createReportRun(payload) {
  return request("/report-runs", { method: "POST", body: jsonBody(payload) }, true);
}

export async function getReportRun(reportRunId) {
  return request(`/report-runs/${encodeURIComponent(reportRunId)}`, { method: "GET" }, true);
}

export async function cancelReportRun(reportRunId) {
  return request(
    `/report-runs/${encodeURIComponent(reportRunId)}/cancel`,
    { method: "POST" },
    true,
  );
}
