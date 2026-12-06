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