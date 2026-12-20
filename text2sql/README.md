# Text-to-SQL Generator (GenAI project)

Ask questions about a database in plain English; Claude writes the SQL, the app validates it, and you can run it safely.

## Features
- **Schema grounding**: DDL plus sample rows are read live from the database and sent to the model.
- **Structured output** via forced tool use (`submit_sql`): SQL, explanation, assumptions.
- **Self-correction loop**: every query is checked (single read-only statement, forbidden keywords, `EXPLAIN` against the real DB). On failure the error is fed back to Claude, up to 2 retries.
- **Safe execution**: read-only SQLite connection, 5 s timeout, 200-row cap.
- **Follow-up questions** that refine the previous query.

## Run
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # then put your ANTHROPIC_API_KEY in .env
uvicorn app:app --reload
```
Open http://127.0.0.1:8000. A sample e-commerce DB (`sample.db`) is created on first start.

## Use your own database
Set `DB_PATH` in `.env` to any SQLite file. For PostgreSQL/MySQL, replace `ro()`, `schema_text()` and `check_sql()` in `app.py` (e.g. with SQLAlchemy and a read-only DB user).

## Notes
- `MODEL` defaults to `claude-sonnet-5-5`; change it in `.env`.
- Never expose this app publicly without authentication and a read-only database account.
- Generated SQL should be reviewed before use on production data.
