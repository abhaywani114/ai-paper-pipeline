import uuid
from pathlib import Path

import pymupdf
from fastapi import APIRouter, BackgroundTasks, Depends, File, HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models.article import Article
from app.models.job import GenerationJob
from app.schemas.article import ArticleDetail, ArticleSummary
from app.schemas.job import JobCreated
from app.services.pipeline import run_pipeline_job

router = APIRouter(prefix="/api/articles", tags=["articles"])
MAX_PDF_SIZE = 50 * 1024 * 1024


def _validate_pdf(file: UploadFile, content: bytes) -> None:
    filename = file.filename or ""
    if Path(filename).suffix.lower() != ".pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are accepted")
    if not content.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="The uploaded file is not a valid PDF")
    if len(content) > MAX_PDF_SIZE:
        raise HTTPException(status_code=413, detail="PDF exceeds the 50 MB size limit")

    try:
        document = pymupdf.open(stream=content, filetype="pdf")
        if document.page_count < 1:
            document.close()
            raise HTTPException(status_code=422, detail="PDF contains no pages")
        document.close()
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=422, detail="Uploaded file could not be parsed as a PDF") from exc


@router.post("/generate", response_model=JobCreated, status_code=202)
async def generate_article(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    content = await file.read(MAX_PDF_SIZE + 1)
    _validate_pdf(file, content)

    filename = file.filename or "upload.pdf"
    stored_name = f"{uuid.uuid4().hex}.pdf"
    stored_path = settings.upload_path / stored_name

    try:
        with stored_path.open("wb") as output:
            output.write(content)
    except Exception:
        stored_path.unlink(missing_ok=True)
        raise

    job = GenerationJob(status="pending", pdf_path=str(stored_path))
    db.add(job)
    db.commit()
    db.refresh(job)

    background_tasks.add_task(run_pipeline_job, job.id, filename)
    return JobCreated(id=job.id, status=job.status)


@router.get("", response_model=list[ArticleSummary])
def list_articles(db: Session = Depends(get_db)):
    articles = db.scalars(select(Article).order_by(Article.created_at.desc())).all()
    return articles


@router.get("/{article_id}", response_model=ArticleDetail)
def get_article(article_id: int, db: Session = Depends(get_db)):
    article = db.get(Article, article_id)
    if article is None:
        raise HTTPException(status_code=404, detail="Article not found")
    return article
