import { afterEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen, within } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import ResearchWorkspacePage from "./pages/ResearchWorkspacePage";
import * as api from "./services/api";

vi.mock("./services/api", () => ({
  listReportRuns: vi.fn(),
  getReportRuns: vi.fn(),
  createReportRun: vi.fn(),
  cancelReportRun: vi.fn(),
}));

afterEach(async () => {
  cleanup();
  vi.clearAllMocks();
});

describe("research workspace journey", () => {
  it("loads the private request list and displays its recorded item", async () => {
    const response = {
      items: [{
        id: "run-journey-1",
        company: { id: "company-journey-1", company_name: "Meridian Materials", ticker: null },
        report_type: "full_report",
        focus_areas: ["Operations"],
        status: "cancelled",
        progress_stage: null,
        created_at: "2026-02-10T09:30:00Z",
        updated_at: "2026-02-10T09:45:00Z",
        as_of_date: null,
        time_horizon: null,
        cancelled_at: "2026-02-10T09:45:00Z",
      }],
      total: 1,
      limit: 20,
      offset: 0,
    };
    api.listReportRuns.mockResolvedValue(response);
    api.getReportRuns.mockResolvedValue(response);

    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><ResearchWorkspacePage /></MemoryRouter>);

    expect(await screen.findByRole("heading", { level: 1 })).toBeInTheDocument();
    expect(await screen.findByText("Meridian Materials")).toBeInTheDocument();
    const requestRow = await screen.findByTestId("report-run-row");
      expect(within(requestRow).getByText(/cancelled/i)).toBeInTheDocument();
  });
});
