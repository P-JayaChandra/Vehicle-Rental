# Security Policy

## Scope
Velora is an academic/demo vehicle rental platform. Payments are simulated and no real payment card data is stored or transmitted.

## Reporting a Vulnerability
Please do **not** open a public issue for security vulnerabilities. Report them privately to the repository maintainer with:
- A concise description of the issue and affected file/route.
- Steps to reproduce.
- Any suggested remediation.

## Hardening Checklist for Production Use
- Replace the default `SECRET_KEY` and demo admin password (`Admin@123`).
- Add CSRF protection, rate limiting, and email verification.
- Enforce stricter password policies using `core.security.password_policy` or `enterprise.customer_rules.validate_password`.
- Use managed database migrations and a certified payment provider.
