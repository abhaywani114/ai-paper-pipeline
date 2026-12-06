from typing import TypedDict

import dspy


class AnalyzePaper(dspy.Signature):
    """Analyze an AI research paper and identify its key aspects."""

    paper_text: str = dspy.InputField()

    paper_metadata: dict = dspy.OutputField()
    perspectives: list[dict] = dspy.OutputField(
        desc="""
        List of research perspectives. Each item must contain:
        - perspective: Description of the perspective.
        - category: One of methodology, architecture, application,
          theory, limitations, other.
        """
    )

class GenerateResearchQuestions(dspy.Signature):
    """Generate meaningful research questions from paper perspectives."""

    paper_metadata: dict = dspy.InputField()
    perspectives: list[dict] = dspy.InputField()
    max_questions: int = dspy.InputField(default=3)

    questions: list[str] = dspy.OutputField()


class ResearchQuestion(dspy.Signature):
    """Analyze a research question using the provided paper content."""

    paper_pages: list[dict] = dspy.InputField()
    question: str = dspy.InputField()


    analysis: dict = dspy.OutputField(
        desc="Detailed reasoning and interpretation answering the research question."
    )

    findings: list[str] = dspy.OutputField(
        desc="Specific factual findings supported by the paper."
    )

    evidence: list[dict] = dspy.OutputField(
        desc="""
        Supporting evidence for each finding. Each item must contain:
        - finding: The finding being supported.
        - page_number: Original PDF page number.
        - source_text: Exact supporting text from the paper.
        Do not fabricate evidence. Return an empty list if evidence is unavailable.
        """
    )


class ArticleSection(TypedDict):
    title: str
    purpose: str
    key_points: list[str]
    related_questions: list[str]

class ArticleOutline(TypedDict):
    title: str
    subtitle: str
    target_audience: str
    introduction: str
    sections: list[ArticleSection]
    conclusion: str

class CompileArticleOutline(dspy.Signature):
    """
        Compile research findings into a coherent technical article outline.
    """

    paper_metadata: dict = dspy.InputField()
    paper_perspectives: list[dict] = dspy.InputField()
    research_findings: list[dict] = dspy.InputField()

    article_outline: ArticleOutline = dspy.OutputField(
        desc="""
        Create a structured technical article outline.
        Organize sections logically.
        Avoid repeating findings.
        Preserve evidence references.
        Distinguish paper contributions from new interpretations.
        """
    )

class WriteArticle(dspy.Signature):
    """Write a detailed, technically accurate article based on the research."""

    paper_metadata: dict = dspy.InputField()
    article_outline: dict = dspy.InputField()
    research_findings: list[dict] = dspy.InputField()

    article: str = dspy.OutputField(
        desc="""
        Write a complete, well-structured technical article in Markdown.

        Requirements:
        - Follow the supplied article outline.
        - Explain technical concepts in sufficient detail.
        - Use research findings and supporting evidence.
        - Preserve technical accuracy.
        - Include page references for claims where evidence provides them.
        - Distinguish the paper's contributions from interpretations.
        - Avoid unsupported claims.
        - Avoid repetitive explanations.
        - Use practical examples and analogies where helpful.
        - Write for the specified target audience.
        - Include an introduction, detailed sections and conclusion.
        """
    )

class VerificationResult(TypedDict):
    is_verified: bool
    issues: list[str]
    suggestions: list[str]
    retries: int

class VerifyArticle(dspy.Signature):
    """Verify the technical article against the original research findings and evidence."""

    article: str = dspy.InputField()
    research_findings: list[dict] = dspy.InputField()

    verification_result: VerificationResult = dspy.OutputField(
        desc="""
        Verify factual accuracy and evidence support.

        - is_verified: True only if all important factual claims are supported.
        - issues: List unsupported, inaccurate, or misleading claims.
        - suggestions: Specific corrections for identified issues.
        - retries: Always return 0. Retry count is managed by LangGraph.
        Do not invent evidence or citations.
        """
    )