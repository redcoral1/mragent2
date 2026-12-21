function displayDate(value) {
  if (!value) return "—";
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return "—";
  return new Intl.DateTimeFormat(undefined, { dateStyle: "medium" }).format(date);
}

function reportTypeLabel(reportType) {
  return reportType === "executive_brief" ? "Executive brief" : "Full report";
}

export default function ReportRunList({
  runs = [],
  loading = false,
  error = "",
  onCancel,
  cancellingId = null,
}) {
  if (loading) {
    return <p className="state-message" role="status" data-testid="report-runs-loading">Loading research requests…</p>;
  }

  if (error) {
    return <p className="state-message state-message--error" role="alert" data-testid="report-runs-error">{error}</p>;
  }

  const visibleRuns = Array.isArray(runs) ? runs : [];

  if (visibleRuns.length === 0) {
    return (
      <p className="state-message" role="status" data-testid="report-runs-empty">
        No research requests yet. Submit a company to start your workspace.
      </p>
    );
  }

  return (
    <div className="table-wrap" data-testid="report-runs-list">
      <table className="data-table">
        <thead>
          <tr>
            <th scope="col">Company</th>
            <th scope="col">Report type</th>
            <th scope="col">Status</th>
            <th scope="col">Submitted</th>
            <th scope="col"><span className="visually-hidden">Actions</span></th>
          </tr>
        </thead>
        <tbody>
          {visibleRuns.map((run) => {
            const companyName = run?.company?.company_name || "Unknown company";
            const isQueued = run?.status === "queued";
            const isCancelling = cancellingId === run?.id;
            return (
              <tr key={run?.id || `${companyName}-${run?.created_at || "unknown"}`} data-testid="report-run-row">
                <th scope="row">
                  <span className="table-primary">{companyName}</span>
                  {run?.company?.ticker ? <span className="table-secondary">{run.company.ticker}</span> : null}
                </th>
                <td>{reportTypeLabel(run?.report_type)}</td>
                <td>
                  <span className={`status-tag status-tag--${isQueued ? "queued" : "cancelled"}`}>
                    {isQueued ? "Queued" : "Cancelled"}
                  </span>
                </td>
                <td>{displayDate(run?.created_at)}</td>
                <td className="table-action-cell">
                  {isQueued ? (
                    <button
                      className="text-action"
                      type="button"
                      data-testid="report-run-cancel"
                      aria-label={`Cancel research request for ${companyName}`}
                      disabled={isCancelling || typeof onCancel !== "function"}
                      onClick={() => onCancel(run.id)}
                    >
                      {isCancelling ? "Cancelling…" : "Cancel"}
                    </button>
                  ) : <span className="muted-text">—</span>}
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
