from typing import TypedDict, Annotated, Literal
import operator


class ResearchFinding(TypedDict):
    id: str
    question: str
    analysis: dict
    findings: list
    evidence: list


class Question(TypedDict):
    id: str
    question: str


class PaperPrespective(TypedDict):
    perspective: str
    category: Literal["methodology", "application", "theory", "other"]

class VerificationResult(TypedDict):
    is_verified: bool
    issues: list[str]
    suggestions: list[str]
    retries: int

class FinalArticle(TypedDict):
    markdown: str
    title: str
    description: str
    keywords: list[str]

class PaperPipelineState(TypedDict):
    pdf_path: str
    paper_text: str

    paper_metadata: dict
    paper_perspectives: list[PaperPrespective]

    research_questions: list[Question]
    visited_questions: Annotated[list[str], operator.add]

    research_findings: Annotated[list[ResearchFinding], operator.add]

    article_outline: dict
    article: str

    verification_result: VerificationResult

    final_article: FinalArticle