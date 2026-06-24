# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the dev server (port 5001)
python app.py

# Run all tests
pytest

# Run a single test file
pytest tests/test_auth.py

# Run a single test
pytest tests/test_auth.py::test_register_success
```

The SQLite database (`expense_tracker.db`) is created at the project root and is gitignored.

## Architecture

This is **Spendly**, a Flask expense tracker designed as a step-by-step student project. Routes and database functions are scaffolded in advance; students implement them incrementally.

**`app.py`** — single-file Flask app. All routes live here. Placeholder routes return string stubs until students implement them. The planned build sequence is encoded in the route comments (Step 1–9).

**`database/db.py`** — students write this from scratch. It must expose three functions:
- `get_db()` — returns a SQLite connection with `row_factory = sqlite3.Row` and `PRAGMA foreign_keys = ON`
- `init_db()` — creates all tables using `CREATE TABLE IF NOT EXISTS`
- `seed_db()` — inserts sample data for development

**`templates/`** — Jinja2 templates, all extending `base.html`. The base layout includes the navbar, footer with Terms/Privacy links, and loads `static/css/style.css` and `static/js/main.js`.

**`static/js/main.js`** — intentionally empty; students add JS as features are built. The landing page's video modal script lives inline in `templates/landing.html` as a `{% block scripts %}` override.

## Key conventions

- The app runs on port **5001** (not 5000) to avoid macOS AirPlay conflicts.
- Currency is displayed in **Indian Rupees (₹)** throughout.
- Auth routes (`/register`, `/login`) currently render templates but don't process POST — that's Step 2/3 in the student sequence.
- There is no Flask-Login or Flask-SQLAlchemy. The project uses raw `sqlite3` and Flask's built-in session.
