import { useState } from "react";
import { createReportRun } from "../services/api.js";

const initialFormData = {
  company_name: "",
  ticker: "",
  country: "",
  website: "",
  sector: "",
  reporting_period: "",
  report_type: "full_report",
  as_of_date: "",
  time_horizon: "",
  focus_areas: "",
};

function optionalValue(value) {
  const trimmed = value.trim();
  return trimmed ? trimmed : undefined;
}

export default function ResearchRequestForm({ onCreated }) {
  const [formData, setFormData] = useState(initialFormData);
  const [validationError, setValidationError] = useState("");
  const [requestError, setRequestError] = useState("");
  const [successMessage, setSuccessMessage] = useState("");
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
       ...prev,
       [name]: type === "checkbox" ? checked : value,
    }));
    setValidationError("");
    setRequestError("");
    setSuccessMessage("");
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setValidationError("");
    setRequestError("");
    setSuccessMessage("");

    const companyName = formData.company_name.trim();
    if (!companyName) {
      setValidationError("Enter a company name to submit a research request.");
      return;
    }
    if (companyName.length > 255) {
      setValidationError("Company name must be 255 characters or fewer.");
      return;
    }

    const website = optionalValue(formData.website);
    if (website) {
      try {
        new URL(website);
      } catch {
        setValidationError("Enter a valid website URL, including https://.");
        return;
      }
    }

    const focusAreas = formData.focus_areas
      .split(",")
      .map((area) => area.trim())
      .filter(Boolean);
    if (focusAreas.length > 20) {
      setValidationError("Add no more than 20 focus areas.");
      return;
    }
    if (focusAreas.some((area) => area.length > 150)) {
      setValidationError("Each focus area must be 150 characters or fewer.");
      return;
    }

    const payload = {
      company_name: companyName,
      report_type: formData.report_type,
      focus_areas: focusAreas,
    };
    const ticker = optionalValue(formData.ticker);
    const country = optionalValue(formData.country);
    const sector = optionalValue(formData.sector);
    const reportingPeriod = optionalValue(formData.reporting_period);
    const timeHorizon = optionalValue(formData.time_horizon);
    if (ticker) payload.ticker = ticker;
    if (country) payload.country = country;
    if (website) payload.website = website;
    if (sector) payload.sector = sector;
    if (reportingPeriod) payload.reporting_period = reportingPeriod;
    if (formData.as_of_date) payload.as_of_date = formData.as_of_date;
    if (timeHorizon) payload.time_horizon = timeHorizon;

    setSubmitting(true);
    try {
      const createdRun = await createReportRun(payload);
      const createdCompany = createdRun?.company?.company_name || companyName;
      setSuccessMessage(`Research request for ${createdCompany} was queued.`);
      setFormData(initialFormData);
      if (typeof onCreated === "function") {
        try {
          await onCreated(createdRun);
        } catch {
          setRequestError("The request was created, but the workspace list could not be refreshed.");
        }
      }
    } catch (error) {
      setRequestError(error?.message || "Unable to submit the research request. Try again.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <form className="request-form" onSubmit={handleSubmit} noValidate data-testid="research-request-form">
      <div className="form-grid">
        <div className="form-field form-field--wide">
          <label htmlFor="company-name">Company name <span aria-hidden="true">*</span></label>
          <input
            className="text-input"
            id="company-name"
            name="company_name"
            type="text"
            value={formData.company_name}
            onChange={handleChange}
            maxLength={255}
            autoComplete="organization"
            required
            data-testid="research-company-name"
          />
        </div>
        <div className="form-field">
          <label htmlFor="report-type">Report type <span aria-hidden="true">*</span></label>
          <select
            className="select-input"
            id="report-type"
            name="report_type"
            value={formData.report_type}
            onChange={handleChange}
            required
            data-testid="research-report-type"
          >
            <option value="full_report">Full report</option>
            <option value="executive_brief">Executive brief</option>
          </select>
        </div>
        <div className="form-field">
          <label htmlFor="ticker">Ticker</label>
          <input className="text-input" id="ticker" name="ticker" value={formData.ticker} onChange={handleChange} maxLength={32} data-testid="research-ticker" />
        </div>
        <div className="form-field">
          <label htmlFor="country">Country</label>
          <input className="text-input" id="country" name="country" value={formData.country} onChange={handleChange} maxLength={100} data-testid="research-country" />
        </div>
        <div className="form-field">
          <label htmlFor="website">Company website</label>
          <input className="text-input" id="website" name="website" type="url" value={formData.website} onChange={handleChange} maxLength={2048} placeholder="https://example.com" data-testid="research-website" />
        </div>
        <div className="form-field">
          <label htmlFor="sector">Sector</label>
          <input className="text-input" id="sector" name="sector" value={formData.sector} onChange={handleChange} maxLength={150} data-testid="research-sector" />
        </div>
        <div className="form-field">
          <label htmlFor="reporting-period">Reporting period</label>
          <input className="text-input" id="reporting-period" name="reporting_period" value={formData.reporting_period} onChange={handleChange} maxLength={100} placeholder="e.g. FY2025" data-testid="research-reporting-period" />
        </div>
        <div className="form-field">
          <label htmlFor="as-of-date">Information as of</label>
          <input className="text-input" id="as-of-date" name="as_of_date" type="date" value={formData.as_of_date} onChange={handleChange} data-testid="research-as-of-date" />
        </div>
        <div className="form-field">
          <label htmlFor="time-horizon">Time horizon</label>
          <input className="text-input" id="time-horizon" name="time_horizon" value={formData.time_horizon} onChange={handleChange} maxLength={100} placeholder="e.g. 3-year outlook" data-testid="research-time-horizon" />
        </div>
        <div className="form-field form-field--wide">
          <label htmlFor="focus-areas">Focus areas</label>
          <input className="text-input" id="focus-areas" name="focus_areas" value={formData.focus_areas} onChange={handleChange} placeholder="Separate areas with commas" data-testid="research-focus-areas" />
          <span className="field-hint">Up to 20 areas, each no longer than 150 characters.</span>
        </div>
      </div>

      {validationError ? <p className="form-message form-message--error" role="alert" data-testid="research-validation-error">{validationError}</p> : null}
      {requestError ? <p className="form-message form-message--error" role="alert" data-testid="research-request-error">{requestError}</p> : null}
      {successMessage ? <p className="form-message form-message--success" role="status" data-testid="research-created-message">{successMessage}</p> : null}

      <div className="form-actions">
        <button className="primary-button" type="submit" disabled={submitting} data-testid="research-submit">
          {submitting ? "Submitting…" : "Submit research request"}
        </button>
      </div>
    </form>
  );
}
