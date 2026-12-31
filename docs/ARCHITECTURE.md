# Architecture Overview

Velora Vehicle Rental is organized into four clean layers:

```text
templates/ + static/    Presentation layer (Jinja2 HTML, CSS, JS)
        │
     app.py             Web/application layer (Flask routes, auth, SQLAlchemy ORM)
        │
  ┌─────┴─────┐
core/     enterprise/   Pure-Python domain & rule layers (no Flask/DB dependency)
        │
    schema.sql          Relational MySQL schema (User, Vehicle, Booking)
```

## Key Layers

1. **Presentation (`templates/`, `static/`)**: Responsive customer storefront, booking checkout, payment simulation, and admin management views.
2. **Application (`app.py`)**: Configures Flask and SQLAlchemy, manages sessions (`login_required`, `admin_required`), checks booking overlap, calculates quotes using `core.pricing` and `core.validators`, and provides `init-db`.
3. **Core Domain Services (`core/`)**: 27 framework-independent service modules covering pricing, availability, validation, security, deposits, loyalty, insurance, invoices, fleet lifecycle, incidents, contracts, compliance, expenses, locations, scheduling, analytics, and reporting.
4. **Enterprise Rule Modules (`enterprise/`)**: 14 standalone rule modules for exact monetary math, booking/vehicle/payment/maintenance lifecycle rules, calendar math, dispatch planning, fleet capacity, risk scoring, SLA quality metrics, and the regional rental policy catalog.
5. **Testing & CI (`tests/`, `.github/workflows/ci.yml`)**: Automated `unittest` discovery suite run on Python 3.10–3.12 via GitHub Actions.

See [docs/modules/INDEX.md](modules/INDEX.md) for module-by-module reference documentation.
