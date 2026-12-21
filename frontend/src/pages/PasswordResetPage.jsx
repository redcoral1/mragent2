import { useState } from "react";
import { Link } from "react-router-dom";
import { confirmPasswordReset, requestPasswordReset } from "../services/api.js";

export default function PasswordResetPage() {
  const [requestData, setRequestData] = useState({ email: "" });
  const [confirmData, setConfirmData] = useState({ token: "", new_password: "" });
  const [requestState, setRequestState] = useState({ loading: false, error: "", success: "" });
  const [confirmState, setConfirmState] = useState({ loading: false, error: "", success: "" });

  const handleRequestChange = (e) => {
    const { name, value, type, checked } = e.target;
    setRequestData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setRequestState({ loading: false, error: "", success: "" });
  };

  const handleConfirmChange = (e) => {
    const { name, value, type, checked } = e.target;
    setConfirmData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setConfirmState({ loading: false, error: "", success: "" });
  };

  const handleRequestSubmit = async (e) => {
    e.preventDefault();
    setRequestState({ loading: true, error: "", success: "" });
    try {
      const response = await requestPasswordReset({ email: requestData.email.trim() });
      setRequestState({ loading: false, error: "", success: response?.message || "If the account exists, reset instructions will be sent." });
    } catch (error) {
      setRequestState({ loading: false, error: error?.message || "Unable to submit the reset request. Try again.", success: "" });
    }
  };

  const handleConfirmSubmit = async (e) => {
    e.preventDefault();
    setConfirmState({ loading: true, error: "", success: "" });
    try {
      const response = await confirmPasswordReset({
        token: confirmData.token.trim(),
        new_password: confirmData.new_password,
      });
      setConfirmState({ loading: false, error: "", success: response?.message || "Password reset completed." });
      setConfirmData({ token: "", new_password: "" });
    } catch (error) {
      setConfirmState({ loading: false, error: error?.message || "Unable to reset the password. Check the token and try again.", success: "" });
    }
  };

  return (
    <section className="auth-page" aria-labelledby="reset-title">
      <div className="auth-panel auth-panel--wide">
        <header className="page-heading">
          <p className="eyebrow">Account recovery</p>
          <h1 className="page-title" id="reset-title">Reset password</h1>
          <p className="page-description">Request reset instructions, or enter a reset token and choose a new password.</p>
        </header>

        <section className="auth-section" aria-labelledby="reset-request-heading">
          <h2 id="reset-request-heading">Request instructions</h2>
          <p className="section-description">The response is the same whether or not an account exists.</p>
          <form className="auth-form" onSubmit={handleRequestSubmit} noValidate data-testid="password-reset-request-form">
            <div className="form-field">
              <label htmlFor="reset-email">Email</label>
              <input
                className="text-input"
                id="reset-email"
                name="email"
                type="email"
                autoComplete="email"
                maxLength={320}
                required
                value={requestData.email}
                onChange={handleRequestChange}
                data-testid="password-reset-email"
              />
            </div>
            {requestState.error ? <p className="form-message form-message--error" role="alert" data-testid="password-reset-request-error">{requestState.error}</p> : null}
            {requestState.success ? <p className="form-message form-message--success" role="status" data-testid="password-reset-request-success">{requestState.success}</p> : null}
            <button className="primary-button" type="submit" disabled={requestState.loading} data-testid="password-reset-request-submit">
              {requestState.loading ? "Sending request…" : "Request reset"}
            </button>
          </form>
        </section>

        <section className="auth-section" aria-labelledby="reset-confirm-heading">
          <h2 id="reset-confirm-heading">Set a new password</h2>
          <p className="section-description">Use the single-use token from your reset instructions.</p>
          <form className="auth-form" onSubmit={handleConfirmSubmit} noValidate data-testid="password-reset-confirm-form">
            <div className="form-field">
              <label htmlFor="reset-token">Reset token</label>
              <input
                className="text-input"
                id="reset-token"
                name="token"
                type="text"
                minLength={32}
                maxLength={512}
                autoComplete="off"
                required
                value={confirmData.token}
                onChange={handleConfirmChange}
                data-testid="password-reset-token"
              />
            </div>
            <div className="form-field">
              <label htmlFor="reset-new-password">New password</label>
              <input
                className="text-input"
                id="reset-new-password"
                name="new_password"
                type="password"
                autoComplete="new-password"
                minLength={12}
                maxLength={128}
                required
                value={confirmData.new_password}
                onChange={handleConfirmChange}
                data-testid="password-reset-new-password"
              />
              <span className="field-hint">Use 12 to 128 characters.</span>
            </div>
            {confirmState.error ? <p className="form-message form-message--error" role="alert" data-testid="password-reset-confirm-error">{confirmState.error}</p> : null}
            {confirmState.success ? <p className="form-message form-message--success" role="status" data-testid="password-reset-confirm-success">{confirmState.success}</p> : null}
            <button className="primary-button" type="submit" disabled={confirmState.loading} data-testid="password-reset-confirm-submit">
              {confirmState.loading ? "Updating password…" : "Set new password"}
            </button>
          </form>
        </section>

        <p className="auth-return"><Link className="text-link" to="/login">Return to sign in</Link></p>
      </div>
    </section>
  );
}
