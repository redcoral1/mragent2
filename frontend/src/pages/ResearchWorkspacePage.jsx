import { useCallback, useEffect, useState } from "react";
import { cancelReportRun, getReportRuns } from "../services/api.js";
import ReportRunList from "../components/ReportRunList.jsx";
import ResearchRequestForm from "../components/ResearchRequestForm.jsx";

export default function ResearchWorkspacePage() {
  const [runs, setRuns] = useState([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [statusFilter, setStatusFilter] = useState("");
  const [cancellingId, setCancellingId] = useState(null);
  const [actionError, setActionError] = useState("");

  const loadRuns = useCallback(async () => {
    setLoading(true);
    setLoadError("");
    try {
      const response = await getReportRuns({ status: statusFilter || undefined, limit: 20, offset: 0 });
      setRuns(Array.isArray(response?.items) ? response.items : []);
      setTotal(Number.isFinite(response?.total) ? response.total : 0);
    } catch (error) {
      setLoadError(error?.message || "Unable to load research requests. Try again.");
      setRuns([]);
      setTotal(0);
    } finally {
      setLoading(false);
    }
  }, [statusFilter]);

  useEffect(() => {
    loadRuns();
  }, [loadRuns]);

  const handleCreated = async () => {
    setStatusFilter("");
    if (!statusFilter) await loadRuns();
  };

  const handleCancel = async (reportRunId) => {
    setActionError("");
    setCancellingId(reportRunId);
    try {
      await cancelReportRun(reportRunId);
      await loadRuns();
    } catch (error) {
      setActionError(error?.message || "Unable to cancel this request. Try again.");
    } finally {
      setCancellingId(null);
    }
  };

  const handleFilterChange = (e) => {
    setStatusFilter(e.target.value);
  };

  const handleRetry = () => {
    loadRuns();
  };

  return (
    <div className="workspace-page">
      <header className="page-heading workspace-heading">
        <div>
          <p className="eyebrow">Private research queue</p>
          <h1 className="page-title">Research workspace</h1>
          <p className="page-description">Submit company research requests and track their recorded queue status.</p>
        </div>
        <div className="workspace-count" aria-live="polite" data-testid="research-run-count">
          <span className="workspace-count-value">{total}</span>
          <span className="workspace-count-label">{total === 1 ? "request" : "requests"}</span>
        </div>
      </header>

      <section className="workspace-section" aria-labelledby="new-request-heading">
        <div className="section-heading">
          <div>
            <h2 id="new-request-heading">New research request</h2>
            <p className="section-description">Choose a report format and set the scope for your company research.</p>
          </div>
        </div>
        <ResearchRequestForm onCreated={handleCreated} />
      </section>

      <section className="workspace-section" aria-labelledby="requests-heading">
        <div className="section-heading section-heading--responsive">
          <div>
            <h2 id="requests-heading">Your requests</h2>
            <p className="section-description">Only requests associated with your account are shown.</p>
          </div>
          <div className="filter-control">
            <label htmlFor="request-status-filter">Status</label>
            <select
              className="select-input"
              id="request-status-filter"
              value={statusFilter}
              onChange={handleFilterChange}
              data-testid="research-status-filter"
            >
              <option value="">All statuses</option>
              <option value="queued">Queued</option>
              <option value="cancelled">Cancelled</option>
            </select>
          </div>
        </div>

        {actionError ? <p className="form-message form-message--error" role="alert" data-testid="research-cancel-error">{actionError}</p> : null}
        {loadError ? (
          <div className="state-block state-block--error">
            <p className="state-message state-message--error" role="alert" data-testid="workspace-load-error">{loadError}</p>
            <button className="secondary-button" type="button" onClick={handleRetry} data-testid="research-retry">Try again</button>
          </div>
        ) : (
          <ReportRunList runs={runs} loading={loading} onCancel={handleCancel} cancellingId={cancellingId} />
        )}
      </section>
    </div>
  );
}
