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

    questions: list[str] = dspy.OutputField()


class ResearchQuestion(dspy.Signature):
    """Analyze a research question using the provided paper content."""

    paper_pages: list[dict] = dspy.InputField()
    question: str = dspy.InputField()

    analysis: dict = dspy.OutputField()
    findings: list[str] = dspy.OutputField()
    evidence: list[dict] = dspy.OutputField()