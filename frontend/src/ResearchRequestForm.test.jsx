import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import ResearchRequestForm from "./components/ResearchRequestForm.jsx";
import { createReportRun } from "./services/api.js";

vi.mock("./services/api.js", () => ({
  createReportRun: vi.fn(),
}));

function renderForm(props = {}) {
  return render(
    <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <ResearchRequestForm {...props} />
    </MemoryRouter>,
  );
}

describe("ResearchRequestForm", () => {
  beforeEach(async () => {
    vi.clearAllMocks();
  });

  it("shows a useful validation message and does not submit without a company name", async () => {
    const user = userEvent.setup();
    renderForm();

    await user.click(screen.getByTestId("research-submit"));

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Enter a company name to submit a research request.",
    );
    expect(createReportRun).not.toHaveBeenCalled();
  });

  it("submits the supported company and scope fields and displays the created request", async () => {
    const user = userEvent.setup();
    const onCreated = vi.fn();
    createReportRun.mockResolvedValue({
      id: "run-1",
      company: { company_name: "Northstar Energy" },
      status: "queued",
    });
    onCreated.mockResolvedValue(undefined);
    renderForm({ onCreated });

    await user.type(screen.getByTestId("research-company-name"), "Northstar Energy");
    await user.selectOptions(screen.getByTestId("research-report-type"), "executive_brief");
    await user.type(screen.getByTestId("research-ticker"), "NSE");
    await user.type(screen.getByTestId("research-focus-areas"), "Operations, Market outlook");
    await user.click(screen.getByTestId("research-submit"));

    expect(await screen.findByRole("status")).toHaveTextContent(
      "Research request for Northstar Energy was queued.",
    );
    expect(createReportRun).toHaveBeenCalledWith({
      company_name: "Northstar Energy",
      report_type: "executive_brief",
      focus_areas: ["Operations", "Market outlook"],
      ticker: "NSE",
    });
    expect(onCreated).toHaveBeenCalledWith({
      id: "run-1",
      company: { company_name: "Northstar Energy" },
      status: "queued",
    });
  });

  it("disables submission while the request is pending and reports an API failure", async () => {
    const user = userEvent.setup();
    let rejectRequest;
    createReportRun.mockImplementation(
      () => new Promise((resolve, reject) => {
        rejectRequest = reject;
      }),
    );
    renderForm();

    await user.type(screen.getByTestId("research-company-name"), "Northstar Energy");
    await user.click(screen.getByTestId("research-submit"));

    expect(await screen.findByRole("button", { name: "Submitting…" })).toBeDisabled();
    rejectRequest(new Error("Workspace unavailable"));

    expect(await screen.findByRole("alert")).toHaveTextContent("Workspace unavailable");
    expect(screen.getByTestId("research-submit")).toBeEnabled();
  });
});
