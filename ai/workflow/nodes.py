
from workflow.state import PaperPipelineState
from utils.pdf_text_extractor import extract_text
from dspy_strom.modules import PaperAnalyzer

dspy_analyze_paper = PaperAnalyzer()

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
    return {
        "research_questions": []
    }


def research_and_analyze(state: PaperPipelineState) -> dict:
    """Researches and analyzes the next unvisited question."""

    return {
        "research_findings": [
            {
                "id": "question-id",
                "question": "Sample research question",
                "analysis": {},
                "findings": [],
                "evidence": []
            }
        ],
        "visited_questions": ["question-id"]
    }


def compile_article_outline(state: PaperPipelineState) -> dict:
    """Compiles an article outline."""
    return {
        "article_outline": {}
    }


def write_article(state: PaperPipelineState) -> dict:
    """Writes an article based on the outline."""
    return {
        "article": "Draft article based on outline"
    }


def verify_article(state: PaperPipelineState) -> dict:
    """Verifies article accuracy and coherence."""
    return {
        "final_article": "Verified and finalized article"
    }


def humanize_article(state: PaperPipelineState) -> dict:
    """Simplifies and humanizes the article."""
    return {
        "humanized_article": "Humanized version of the article"
    }

def if_all_questions_visited(state: PaperPipelineState) -> str:
    """Checks if all research questions have been visited."""
    return "Complete" if len(state["visited_questions"]) >= len(state["research_questions"]) else "Continue"
