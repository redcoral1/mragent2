import { afterEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import ReportRunList from "./components/ReportRunList";
import * as api from "./services/api";

vi.mock("./services/api", () => ({
  listReportRuns: vi.fn(),
  getReportRuns: vi.fn(),
  cancelReportRun: vi.fn(),
}));

afterEach(async () => {
  cleanup();
  vi.clearAllMocks();
});

describe("ReportRunList", () => {
  it("shows a supplied research request and its recorded status", async () => {
    const response = {
      items: [{
        id: "run-1",
        company: { id: "company-1", company_name: "Northstar Systems", ticker: "NSS" },
        report_type: "executive_brief",
        focus_areas: [],
        status: "queued",
        progress_stage: null,
        created_at: "2026-01-02T10:00:00Z",
        updated_at: "2026-01-02T10:00:00Z",
        as_of_date: null,
        time_horizon: null,
        cancelled_at: null,
      }],
      total: 1,
      limit: 20,
      offset: 0,
    };
    api.listReportRuns.mockResolvedValue(response);
    api.getReportRuns.mockResolvedValue(response);

    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><ReportRunList runs={response.items} /></MemoryRouter>);

    expect(await screen.findByText("Northstar Systems")).toBeInTheDocument();
    expect(await screen.findByText(/queued/i)).toBeInTheDocument();
  });
});
