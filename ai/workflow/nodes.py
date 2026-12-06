
from workflow.state import PaperPipelineState
from utils.pdf_text_extractor import extract_text
from dspy_strom.modules import ArticleHumanizer, ArticleOutlineCompiler, ArticleVerifier, ArticleWriter, PaperAnalyzer, ResearchAnalyzer, ResearchQuestionGenerator
import uuid

dspy_analyze_paper = PaperAnalyzer()
dspy_generate_questions = ResearchQuestionGenerator()
dspy_research_and_analyze = ResearchAnalyzer()
dspy_compile_article_outline = ArticleOutlineCompiler()
dspy_article_writer = ArticleWriter()
dspy_article_verifier = ArticleVerifier()
dspy_article_humanizer = ArticleHumanizer()

def extract_pdf_text(state: PaperPipelineState) -> dict:
    """Extracts text from a PDF file."""
    return {
        "paper_text": extract_text(state["pdf_path"])
    }


def analyze_paper(state: PaperPipelineState) -> dict:
    """Extracts paper metadata and perspectives."""
    result = dspy_analyze_paper(    
        paper_text=state["paper_text"]
    )
    return {
        "paper_metadata": result.paper_metadata,
        "paper_perspectives": result.perspectives
    }


def generate_research_questions(state: PaperPipelineState) -> dict:
    """Generates research questions."""
    result = dspy_generate_questions(
        paper_metadata=state["paper_metadata"],
        perspectives=state["paper_perspectives"]
    )
    return {
        "research_questions": [
            {
                "id": uuid.uuid4(),
                "question": question
            }
            for question in result.questions
        ]
    }


def research_and_analyze(state: PaperPipelineState) -> dict:
    """Researches and analyzes the next unvisited question."""
    question_to_visit = next((
        (q for q in state["research_questions"] if q["id"] not in state["visited_questions"])), None)
    if not question_to_visit:
        return {
            "research_findings": [],
            "visited_questions": state["visited_questions"]
        }

    result = dspy_research_and_analyze(
        paper_pages=state["paper_text"],
        question=question_to_visit["question"]
    )

    return {
        "research_findings": [
            {
                "id": uuid.uuid4(),
                "question": question_to_visit["question"],
                "analysis": result.analysis,
                "findings": result.findings,
                "evidence": result.evidence
            }
        ],
        "visited_questions": [question_to_visit["id"]]
    }


def compile_article_outline(state: PaperPipelineState) -> dict:
    """Compiles an article outline."""
    
    result = dspy_compile_article_outline(
        paper_metadata=state["paper_metadata"],
        paper_perspectives=state["paper_perspectives"],
        research_findings=state["research_findings"]
    )

    return {
        "article_outline": result.article_outline
    }


def write_article(state: PaperPipelineState) -> dict:
    """Writes an article based on the outline."""
    result = dspy_article_writer(
        paper_metadata=state["paper_metadata"],
        article_outline=state["article_outline"],
        research_findings=state["research_findings"]
    )
    return {
        "article": result.article
    }

def verify_article(state: PaperPipelineState) -> dict:
    """Verifies article accuracy and coherence."""

    result = dspy_article_verifier(
        article=state["article"],
        research_findings=state["research_findings"]
    )

    verification = result.verification_result

    previous_retries = state.get("verification_result", {}).get("retries", 0)

    verification["retries"] = previous_retries + (
        0 if verification["is_verified"] else 1
    )

    return {
        "verification_result": verification
    }

def humanize_article(state: PaperPipelineState) -> dict:
    """Simplifies and humanizes the article."""
    result = dspy_article_humanizer(
        article=state["article"]
    )
    return {
        "final_article": {
            "markdown": result.humanized_article,
            "title": result.article_title,
            "description": result.article_description,
            "keywords": result.article_keywords
        }
    }

def if_all_questions_visited(state: PaperPipelineState) -> str:
    """Checks if all research questions have been visited."""
    return "Complete" if len(state["visited_questions"]) >= len(state["research_questions"]) else "Continue"

def if_article_verified(state: PaperPipelineState) -> str:
    """Checks if the article has been verified."""
    verification = state["verification_result"]

    if verification["is_verified"]:
        return "Complete"

    if verification["retries"] >= 3:
        return "Complete"

    return "Continue"