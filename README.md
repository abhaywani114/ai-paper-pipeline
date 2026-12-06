# PaperPipeline

PaperPipeline turns research papers into readable, evidence-grounded technical articles.

The repository contains three focused components:

- `ai/` — LangGraph, DSPy, and PyMuPDF article-generation pipeline
- `backend/` — FastAPI, SQLAlchemy, SQLite, and Alembic API
- `frontend/` — Next.js article upload, status, library, and reader interface

## Features

- Upload PDF research papers
- Generate technical articles through the existing AI pipeline
- Monitor generation jobs in real time
- Browse generated article metadata
- Read complete Markdown articles with tables, code, equations, and blockquotes

## Prerequisites

- Python 3.12+
- Node.js 20+
- `uv`
- An OpenAI-compatible API key and model supported by the AI configuration

## Configuration

Create an environment file at the repository root:

```bash
touch .env
```

Configure the AI pipeline:

```env
OPENAI_API_KEY=your-api-key
AI_MODEL=openai/gpt-4.1-mini
```

The frontend environment is configured separately:

```bash
cd frontend
cp .env.example .env.local
```

A backend environment file can be created from `backend/.env.example`:

```env
DATABASE_URL=sqlite:///./paperpipeline.db
UPLOAD_DIR=./storage/uploads
CORS_ORIGINS=http://localhost:3000
```

## Run with Docker Compose

The repository includes a single Compose stack for the frontend and backend:

```bash
cp .env.example .env
docker compose up --build
```

Set `OPENAI_API_KEY` in `.env`, or export it before startup:

```bash
export OPENAI_API_KEY=your-api-key
export AI_MODEL=openai/gpt-4.1-mini
docker compose up --build
```

Open:

- Frontend: <http://localhost:3000>
- Backend API: <http://localhost:8000>
- Swagger: <http://localhost:8000/docs>

Named volumes persist the SQLite database and uploaded PDFs.

To stop the stack:

```bash
docker compose down
```

## Start the backend locally

```bash
cd backend
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend documentation:

- Swagger: <http://localhost:8000/docs>
- Health: <http://localhost:8000/api/health>

## Start the frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open <http://localhost:3000>.

## API overview

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/articles/generate` | Upload a PDF and start generation |
| `GET` | `/api/jobs/{job_id}` | Check generation status |
| `GET` | `/api/articles` | List generated articles |
| `GET` | `/api/articles/{article_id}` | Retrieve a complete article |

Generate an article from the command line:

```bash
curl -F "file=@/path/to/paper.pdf" \
  http://localhost:8000/api/articles/generate
```

The response contains a generation job ID:

```json
{
  "id": 1,
  "status": "pending"
}
```

Check the job:

```bash
curl http://localhost:8000/api/jobs/1
```

When the job completes, the response includes the associated article ID.

## Project structure

```text
PaperPipeline/
├── ai/
│   ├── generate_article.py
│   ├── dspy_strom/
│   ├── utils/
│   └── workflow/
├── backend/
│   ├── app/
│   ├── alembic/
│   ├── storage/uploads/
│   └── pyproject.toml
└── frontend/
    ├── app/
    ├── components/
    ├── lib/
    └── package.json
```

## Development checks

Backend:

```bash
cd backend
uv run python -m compileall -q app alembic
uv run alembic upgrade head
```

Frontend:

```bash
cd frontend
npm run build
```

## Storage

SQLite data and uploaded PDFs are stored locally:

- Database: `backend/paperpipeline.db`
- Uploads: `backend/storage/uploads/`

These generated files should not be committed to source control.
