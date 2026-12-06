import sys
from datetime import datetime, timezone
from pathlib import Path

from app.database import SessionLocal
from app.models.article import Article
from app.models.job import GenerationJob


_PROJECT_ROOT = Path(__file__).resolve().parents[3]
_AI_DIR = _PROJECT_ROOT / "ai"
if str(_AI_DIR) not in sys.path:
    sys.path.insert(0, str(_AI_DIR))


def _invoke_pipeline(pdf_path: str) -> dict:
    # Import lazily so backend startup and API imports do not initialize the AI stack unnecessarily.
    from workflow.graph import invoke_workflow

    result = invoke_workflow(pdf_path)
    final_article = result.get("final_article")
    if isinstance(final_article, dict):
        return {
            "markdown": final_article["markdown"],
            "title": final_article["title"],
            "description": final_article["description"],
            "keywords": final_article["keywords"],
        }

    # Support a normalized top-level result in case the workflow interface is updated.
    for key in ("markdown", "title", "description", "keywords"):
        if key not in result:
            raise RuntimeError(f"AI pipeline result is missing '{key}'")
    return {
        "markdown": result["markdown"],
        "title": result["title"],
        "description": result["description"],
        "keywords": result["keywords"],
    }


def run_pipeline_job(job_id: int, original_filename: str) -> None:
    db = SessionLocal()
    try:
        job = db.get(GenerationJob, job_id)
        if job is None:
            return

        job.status = "processing"
        job.error_message = None
        db.commit()

        result = _invoke_pipeline(job.pdf_path)

        article = Article(
            title=result["title"],
            description=result["description"],
            keywords=result["keywords"],
            markdown=result["markdown"],
            original_filename=original_filename,
            pdf_path=job.pdf_path,
        )
        db.add(article)
        db.flush()

        job.article_id = article.id
        job.status = "completed"
        job.completed_at = datetime.now(timezone.utc)
        job.error_message = None
        db.commit()
    except Exception as exc:
        db.rollback()
        job = db.get(GenerationJob, job_id)
        if job is not None:
            job.status = "failed"
            job.error_message = str(exc)[:2000]
            job.completed_at = datetime.now(timezone.utc)
            db.commit()
    finally:
        db.close()
