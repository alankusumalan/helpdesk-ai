# 🎧 HelpDesk AI — Customer Support Copilot

A beginner-friendly AI Engineering portfolio project built with Python, Streamlit and Groq.

## What it does (v0.1)
- Analyzes simulated incoming customer support messages.
- Suggests ticket category: Shipping, Payment, Returns, Product, Account, Other (UI in Indonesian).
- Suggests priority, summary, next steps, and a draft reply for human review.
- Flags high-risk/account tickets for human escalation.
- Displays a session-only ticket dashboard and exports JSON.

> This is a demo, not a production help desk. It does not send messages or process refunds. Avoid submitting real customer personal data. A basic email/phone masking step is included but is not comprehensive.

## Project files
- `streamlit_app.py` — Web UI and per-session ticket dashboard
- `ticket_ai.py` — Groq integration, JSON schema and validation
- `requirements.txt` — Python dependencies
- `.streamlit/config.toml` — Light blue theme
- `tests/test_ticket_ai.py` — Offline unit tests

## Local run

```bash
python -m pip install -r requirements.txt
streamlit run streamlit_app.py
```

Create a local `.streamlit/secrets.toml` (never commit this file):

```toml
GROQ_API_KEY = "your_groq_key"
APP_PASSWORD = "your_strong_demo_password"
```

Or paste the same secrets in Streamlit Community Cloud app settings.

## Tests

```bash
python -m unittest discover -s tests -v
```

No API key is required for offline tests.

## Example test questions
1. "Paket saya terlambat tiga hari dan belum ada informasi dari kurir."
2. "Barang yang saya terima rusak, saya ingin mengetahui prosedur retur."
3. "Saya tidak bisa masuk akun dan mendapat pemberitahuan login tidak dikenal."

## Planned improvements
- Ticket status workflow and editable agent responses
- Policy knowledge base (RAG)
- SQLite/PostgreSQL persistent storage
- AI evaluation benchmark and GitHub Actions
- Audit trail and role-based access
