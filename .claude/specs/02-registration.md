# Spec: Registration

## Overview
Implement POST handling for the `/register` route so new users can create an account. The route currently only serves a GET (renders the form). This step wires up form validation, duplicate-email detection, password hashing, and database insertion. On success a success message is shown and then the user is redirected to `/login`. On failure the form re-renders with an inline error. This step also adds `app.secret_key`, which is a prerequisite for Flask sessions used in Step 3 (Login).

## Depends on
- Step 1 — Database Setup (users table and `get_db()` must exist)

## Routes
- `GET /register` — render registration form — public (already exists, no change)
- `POST /register` — process registration form — public (new handler to implement)

## Database changes
No database changes. The `users` table already exists with: `id`, `name`, `email`, `password_hash`, `created_at`.

## Templates
- **Modify:** `templates/register.html` — no changes needed; it already has `{% if error %}` block and `method="POST" action="/register"`.

## Files to change
- `app.py` — add `secret_key`; extend `register()` with POST handling; add `request`, `redirect`, `url_for`, `session` to Flask imports; add `generate_password_hash` import.

## Files to create
None.

## New dependencies
No new dependencies.

## Rules for implementation
- No SQLAlchemy or ORMs — use raw `sqlite3` via `get_db()`
- Parameterised queries only — never string-format SQL
- Hash passwords with `werkzeug.security.generate_password_hash`
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- Set `app.secret_key` to a string literal (e.g. `"spendly-dev-secret"`) — required for Step 3 sessions
- Validate server-side: name, email, and password must be non-empty; password must be ≥ 8 characters
- Check for duplicate email before inserting; return a user-friendly error if taken
- On success: redirect to `url_for('login')` — no session is set in this step (that is Step 3)
- On failure: pass `error=<message>` back to `render_template("register.html")`; preserve entered name and email in the template by passing them back so the user doesn't retype everything
- Use `methods=["GET", "POST"]` on the route decorator

## Definition of done
- [ ] Submitting the form with a new name/email/password inserts a row into `users` and redirects to `/login`
- [ ] Submitting with an email that already exists re-renders the form with an error message (no crash, no duplicate row)
- [ ] Submitting with a missing field or password shorter than 8 characters re-renders the form with an error message
- [ ] Password is stored as a hash (not plaintext) — confirm by inspecting the DB with `sqlite3 expense_tracker.db "SELECT password_hash FROM users LIMIT 3;"`
- [ ] Previously entered name and email are preserved in the form on validation error
- [ ] App starts without errors (`python app.py`)
- [ ] No existing tests break (`pytest`)
