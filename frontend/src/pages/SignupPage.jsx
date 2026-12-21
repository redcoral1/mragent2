import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import * as api from "../services/api";

export default function SignupPage() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({ email: "", password: "" });
  const [error, setError] = useState("");
  const [success, setSuccess] = useState(false);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setSuccess(false);

    if (!formData.email.trim()) {
      setError("Enter your email address.");
      return;
    }
    if (formData.password.length < 12) {
      setError("Password must be at least 12 characters.");
      return;
    }

    setIsSubmitting(true);
    try {
      await api.signup({ email: formData.email.trim(), password: formData.password });
      setSuccess(true);
      navigate("/login", { replace: true, state: { message: "Your account is ready. Sign in to continue." } });
    } catch (requestError) {
      setError(requestError?.message || "We could not create your account. Please try again.");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <main className="auth-page">
      <section className="auth-panel" aria-labelledby="signup-title">
        <p className="eyebrow">Company Research Workspace</p>
        <h1 id="signup-title" className="page-title">Create your account</h1>
        <p className="auth-intro">Sign up to submit and track private company research requests.</p>
        {error && <p className="form-message form-message--error" role="alert">{error}</p>}
        {success && <p className="form-message form-message--success" role="status">Account created. Redirecting to sign in…</p>}
        <form className="auth-form" onSubmit={handleSubmit} noValidate>
          <label className="field-label" htmlFor="signup-email">Email address</label>
          <input
            className="text-input"
            id="signup-email"
            name="email"
            type="email"
            autoComplete="email"
            maxLength={320}
            value={formData.email}
            onChange={handleChange}
            required
            data-testid="signup-email"
          />
          <label className="field-label" htmlFor="signup-password">Password</label>
          <input
            className="text-input"
            id="signup-password"
            name="password"
            type="password"
            autoComplete="new-password"
            minLength={12}
            maxLength={128}
            value={formData.password}
            onChange={handleChange}
            required
            aria-describedby="password-guidance"
            data-testid="signup-password"
          />
          <p className="field-hint" id="password-guidance">Use 12–128 characters.</p>
          <button className="primary-button" type="submit" disabled={isSubmitting} data-testid="signup-submit">
            {isSubmitting ? "Creating account…" : "Create account"}
          </button>
        </form>
        <p className="auth-footer">Already registered? <Link className="text-link" to="/login">Sign in</Link></p>
      </section>
    </main>
  );
}
