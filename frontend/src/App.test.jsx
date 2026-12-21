import { afterEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import App from "./App";
import { AuthProvider } from "./auth/AuthContext.jsx";
import * as api from "./services/api";

vi.mock("./services/api", () => ({
  signup: vi.fn(),
  login: vi.fn(),
  refreshSession: vi.fn().mockRejectedValue(new Error("No active session")),
  setAccessToken: vi.fn(),
  setUnauthorizedHandler: vi.fn(),
  logout: vi.fn(),
  requestPasswordReset: vi.fn(),
  confirmPasswordReset: vi.fn(),
  getReportRuns: vi.fn().mockResolvedValue({ items: [], total: 0, limit: 20, offset: 0 }),
  createReportRun: vi.fn(),
  cancelReportRun: vi.fn(),
}));

afterEach(async () => {
  cleanup();
  vi.clearAllMocks();
});

describe("App", () => {
  it("renders the sign-in screen when there is no active session", async () => {
    render(<MemoryRouter initialEntries={["/login"]} future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><AuthProvider><App /></AuthProvider></MemoryRouter>);
    const heading = await screen.findByRole("heading", { level: 1 });
    expect(heading.textContent.trim()).not.toBe("");
    expect(api.refreshSession).toHaveBeenCalled();
  });
});
