import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { login } from "../services/api.js";

export default function LoginPage() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({ email: "", password: "" });
  const [submitting, setSubmitting] = useState(false);
  const [errorMessage, setErrorMessage] = useState("");

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setErrorMessage("");
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setErrorMessage("");
    setSubmitting(true);
    try {
      await login({ email: formData.email.trim(), password: formData.password });
      navigate("/workspace", { replace: true });
    } catch (error) {
      setErrorMessage(error?.message || "Unable to sign in. Check your details and try again.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="auth-page" aria-labelledby="login-title">
      <div className="auth-panel">
        <header className="page-heading">
          <p className="eyebrow">Research workspace</p>
          <h1 className="page-title" id="login-title">Sign in</h1>
          <p className="page-description">Sign in to manage your private company research requests.</p>
        </header>

        <form className="auth-form" onSubmit={handleSubmit} noValidate data-testid="login-form">
          <div className="form-field">
            <label htmlFor="login-email">Email</label>
            <input
              className="text-input"
              id="login-email"
              name="email"
              type="email"
              autoComplete="email"
              maxLength={320}
              required
              value={formData.email}
              onChange={handleChange}
              data-testid="login-email"
            />
          </div>
          <div className="form-field">
            <label htmlFor="login-password">Password</label>
            <input
              className="text-input"
              id="login-password"
              name="password"
              type="password"
              autoComplete="current-password"
              minLength={1}
              maxLength={128}
              required
              value={formData.password}
              onChange={handleChange}
              data-testid="login-password"
            />
          </div>
          {errorMessage ? <p className="form-message form-message--error" role="alert" data-testid="login-error">{errorMessage}</p> : null}
          <button className="primary-button auth-submit" type="submit" disabled={submitting} data-testid="login-submit">
            {submitting ? "Signing in…" : "Sign in"}
          </button>
        </form>

        <nav className="auth-links" aria-label="Account help">
          <Link className="text-link" to="/password-reset">Forgot password?</Link>
          <span>New to MRAgent2? <Link className="text-link" to="/signup">Create an account</Link></span>
        </nav>
      </div>
    </section>
  );
}
