FROM ghcr.io/astral-sh/uv:python3.14-bookworm-slim

WORKDIR /app

COPY ai/pyproject.toml ai/uv.lock* /app/ai/
COPY ai/ /app/ai/
COPY backend/pyproject.toml backend/uv.lock /app/backend/
COPY backend/ /app/backend/

WORKDIR /app/backend
RUN uv sync --frozen

RUN mkdir -p /app/backend/data /app/backend/storage/uploads

EXPOSE 8000

CMD ["sh", "-c", "uv run alembic upgrade head && uv run uvicorn app.main:app --host 0.0.0.0 --port 8000"]
