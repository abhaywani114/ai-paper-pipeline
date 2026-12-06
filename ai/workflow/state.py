from typing import TypedDict, Annotated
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


class PaperPipelineState(TypedDict):
    pdf_path: str
    paper_text: str

    paper_metadata: dict
    paper_perspectives: list

    research_questions: list[Question]
    visited_questions: Annotated[list[str], operator.add]

    research_findings: Annotated[list[ResearchFinding], operator.add]

    article_outline: dict
    article: str
    final_article: str