import { act, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { AuthProvider, useAuth } from "./AuthContext.jsx";
import * as api from "../services/api.js";

vi.mock("../services/api.js", () => ({
  login: vi.fn(),
  logout: vi.fn(),
  refreshSession: vi.fn(),
  setAccessToken: vi.fn(),
  setUnauthorizedHandler: vi.fn(),
}));

function AuthProbe() {
  const { accessToken, status, signIn, signOut } = useAuth();

  return (
    <section>
      <p role="status" data-testid="auth-status">{status}</p>
      <output data-testid="auth-access-token">{accessToken || "No access token"}</output>
      <button
        type="button"
        onClick={() => signIn({ email: "analyst@example.com", password: "secure-password-123" })}
      >
        Sign in through context
      </button>
      <button type="button" onClick={() => signOut()}>
        Sign out through context
      </button>
    </section>
  );
}

function renderAuthProbe() {
  return render(
    <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <AuthProvider>
        <AuthProbe />
      </AuthProvider>
    </MemoryRouter>,
  );
}

describe("AuthContext session behavior", () => {
  beforeEach(async () => {
    vi.clearAllMocks();
  });

  it("restores a session, signs in, and clears the in-memory token on sign out", async () => {
    const user = userEvent.setup();
    api.refreshSession.mockResolvedValue("restored-access-token");
    api.login.mockResolvedValue({
      access_token: "new-access-token",
      token_type: "bearer",
      expires_in: 900,
    });
    api.logout.mockResolvedValue(null);

    renderAuthProbe();

    expect(await screen.findByTestId("auth-status")).toHaveTextContent("authenticated");
    expect(await screen.findByTestId("auth-access-token")).toHaveTextContent("restored-access-token");
    expect(api.refreshSession).toHaveBeenCalledOnce();

    await user.click(await screen.findByRole("button", { name: "Sign in through context" }));
    expect(await screen.findByTestId("auth-access-token")).toHaveTextContent("new-access-token");
    expect(api.login).toHaveBeenCalledWith({
      email: "analyst@example.com",
      password: "secure-password-123",
    });

    await user.click(await screen.findByRole("button", { name: "Sign out through context" }));
    expect(await screen.findByTestId("auth-status")).toHaveTextContent("anonymous");
    expect(await screen.findByTestId("auth-access-token")).toHaveTextContent("No access token");
    expect(api.logout).toHaveBeenCalledOnce();
    expect(api.setAccessToken).toHaveBeenLastCalledWith(null);
  });

  it("becomes anonymous when session restoration fails", async () => {
    api.refreshSession.mockRejectedValue(new Error("No active session"));

    renderAuthProbe();

    expect(await screen.findByTestId("auth-status")).toHaveTextContent("anonymous");
    expect(await screen.findByTestId("auth-access-token")).toHaveTextContent("No access token");
    expect(api.setAccessToken).toHaveBeenCalledWith(null);
  });

  it("clears the current session when the API client reports an unauthorized session", async () => {
    const user = userEvent.setup();
    let unauthorizedHandler;
    api.refreshSession.mockResolvedValue("restored-access-token");
    api.setUnauthorizedHandler.mockImplementation((handler) => {
      unauthorizedHandler = handler;
    });

    renderAuthProbe();

    expect(await screen.findByTestId("auth-status")).toHaveTextContent("authenticated");
    await user.click(await screen.findByRole("button", { name: "Sign in through context" }));
    api.login.mockResolvedValue({ access_token: "unused-token" });

    // Simulate the shared API client's 401 callback after a session is established.
    expect(typeof unauthorizedHandler).toBe("function");
    act(() => unauthorizedHandler());

    expect(await screen.findByTestId("auth-status")).toHaveTextContent("anonymous");
    expect(await screen.findByTestId("auth-access-token")).toHaveTextContent("No access token");
  });
});
