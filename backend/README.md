# PaperPipeline Backend

Minimal FastAPI backend that stores PDFs and generated articles and runs the existing AI workflow in a FastAPI background task.

## Requirements

- Python 3.12+
- `uv`
- Existing `ai` project dependencies and `OPENAI_API_KEY` in the repository `.env`

## Setup

```bash
cd backend
uv sync
uv run alembic upgrade head
cp .env.example .env
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

If the API runs from another working directory, set absolute paths in `.env`.

## API examples

Swagger UI: <http://localhost:8000/docs>

Generate an article:

```bash
curl -F "file=@/path/to/paper.pdf" http://localhost:8000/api/articles/generate
```

Check a job:

```bash
curl http://localhost:8000/api/jobs/1
```

List articles:

```bash
curl http://localhost:8000/api/articles
```

Retrieve one article:

```bash
curl http://localhost:8000/api/articles/1
```

The SQLite database defaults to `backend/paperpipeline.db` and uploads default to `backend/storage/uploads`.
