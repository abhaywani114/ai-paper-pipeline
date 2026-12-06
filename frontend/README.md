# PaperPipeline Frontend

A minimal Next.js frontend for uploading research PDFs and reading generated technical articles.

## Requirements

- Node.js 20+
- The PaperPipeline FastAPI backend running on port 8000

## Setup

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

Open <http://localhost:3000>.

Set the backend URL in `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Pages

- `/` — dashboard and recent articles
- `/generate` — PDF upload
- `/jobs/[id]` — generation status polling
- `/articles` — article library
- `/articles/[id]` — Markdown article reader

## Production build

```bash
npm run build
npm start
```
