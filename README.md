# ADK Data Agent (CSV) — FastAPI + Cloud Run

A minimal, production-shaped **Google ADK** agent that can **load and analyze a CSV** via function tools.  
It exposes a `/chat` API (with Swagger) and a tiny web UI, ships as a Docker image, and runs on **Cloud Run**.

> ✅ Built with: Google ADK • FastAPI • Uvicorn • Pydantic • Pandas • Docker • Cloud Run

---

## Demo (Screenshots)

> Put your screenshots in `docs/images/` and keep the same filenames below so the images show up on GitHub.

| What | Screenshot                                         |
|---|----------------------------------------------------|
| Deployed UI on Cloud Run | ![Cloud Run UI](docs/images/cloudrun-deployed.png) |
| Swagger (live API docs) | ![Swagger UI](docs/images/swagger.png)             |
| Cloud Run deployment success | ![Cloud Run Deployed](docs/images/cloudrun-ui.png) |
| Running locally in IntelliJ | ![Local run](docs/images/local-run.png)            |


## Why this exists

Most ADK examples live in notebooks. This repo shows all the **missing production steps** to make a real service:
- Function tools + session/runner wiring.
- HTTP API and a super-simple browser chat page.
- Environment config (no secrets in code).
- Containerization and **one-command Cloud Run deploy**.

---

## Features

- **ADK function tools** for CSV analysis:
    - `csv_load(path)`, `csv_columns()`, `csv_summary()`, `csv_mean(column)`
- **Session + Runner** with streaming event handling.
- **FastAPI** app:
    - `/` = tiny web chat page
    - `/chat` = JSON API
    - `/docs` = Swagger UI
- **12-factor config** via environment variables.
- **Dockerfile** and Cloud Run deploy command.

> You can extend this starter with file upload, more stats (median, groupby, filter), Cloud Storage, etc.

---

## Quickstart (Local)

### 1) Install deps (inside your venv)
```bash
pip install -r requirements.txt
