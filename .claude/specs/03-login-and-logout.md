# Spec: Login and Logout

## Overview
Implement POST handling for the `/login` route and a working `/logout` route so users can authenticate and end their session. The `/login` route currently only serves GET. This step wires up credential validation using `check_password_hash`, sets a Flask session on success, and redirects the user onwards. The `/logout` route replaces the existing string stub by clearing the session and redirecting to `/login`. This step also introduces a `login_required` helper that later steps will use to guard protected routes.

## Depends on
- Step 1 — Database Setup (`users` table and `get_db()` must exist)
- Step 2 — Registration (users must be able to create accounts before they can log in)

## Routes
- `GET /login` — render login form — public (already exists, no change needed)
- `POST /login` — validate credentials, set session, redirect — public (new handler)
- `GET /logout` — clear session, redirect to `/login` — public (replace stub)

## Database changes
No database changes. The `users` table already has `id`, `name`, `email`, `password_hash`, `created_at`.

## Templates
- **Modify:** `templates/login.html` — no markup changes needed; it already has `{% if error %}`, `method="POST" action="/login"`, and email/password fields.

## Files to change
- `app.py`
  - Add `check_password_hash` to the existing werkzeug import line
  - Add `methods=["GET", "POST"]` to the `login` route decorator
  - Extend `login()` with POST handling: look up user by email, verify password with `check_password_hash`, set `session["user_id"]` and `session["user_name"]` on success, redirect to `url_for("landing")` on success (dashboard comes in Step 5), re-render with error on failure
  - Replace the `logout()` stub with a real implementation: call `session.clear()` then redirect to `url_for("login")`
  - Add a `login_required` helper function (above the routes) that returns `session.get("user_id")` if present, otherwise calls `redirect(url_for("login"))` and returns `None`

## Files to create
None.

## New dependencies
No new dependencies. `check_password_hash` is already part of `werkzeug.security`.

## Rules for implementation
- No SQLAlchemy or ORMs — use raw `sqlite3` via `get_db()`
- Parameterised queries only — never string-format SQL
- Verify passwords with `werkzeug.security.check_password_hash`
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- Use a single generic error message for bad credentials: "Invalid email or password." — never reveal whether the email exists
- On POST success: set `session["user_id"]` (integer) and `session["user_name"]` (string), redirect to `url_for("landing")` as a placeholder until the dashboard route exists in Step 5
- On POST failure: re-render `login.html` with `error="Invalid email or password."` — do not preserve the entered email in the form on failure
- `logout()` must use `session.clear()`, then `redirect(url_for("login"))`
- `login_required` is a plain helper function, not a decorator — protected routes will call it at the top of their function body

## Definition of done
- [ ] Submitting the login form with valid credentials (e.g. demo@spendly.com / demo123) sets the session and redirects away from `/login`
- [ ] Submitting with a wrong password re-renders the form with "Invalid email or password." and no crash
- [ ] Submitting with an email that does not exist shows the same generic error (no crash)
- [ ] Submitting with empty fields shows an error message
- [ ] Visiting `/logout` clears the session and redirects to `/login`
- [ ] After logout, a call to `login_required()` inside a route returns `None` and redirects to `/login`
- [ ] App starts without errors (`python app.py`)
- [ ] No existing tests break (`pytest`)
