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


class HumanizeArticle(dspy.Signature):
    """
    Transform technical research articles into engaging, relatable explanations
    while preserving their complete technical and scientific content.
    """

    article: str = dspy.InputField(
        desc="The complete, technically verified research article in Markdown."
    )

    article_title: str = dspy.OutputField(
        desc="An accurate, engaging title that preserves the paper's subject."
    )

    article_description: str = dspy.OutputField(
        desc="A concise description of the article's research focus and contributions."
    )

    article_keywords: list[str] = dspy.OutputField(
        desc="Relevant technical concepts, methods, and research keywords."
    )

    humanized_article: str = dspy.OutputField(
        desc="""
        Rewrite the article into an accessible, engaging technical explanation
        while preserving its original scientific meaning, technical depth,
        evidence, and research conclusions.

        CORE OBJECTIVE:
        Make complex research understandable through human reasoning,
        everyday experiences, meaningful analogies, and practical examples.
        The result must remain a technically detailed research article,
        not a simplified summary or popular-science overview.

        1. HUMAN ANALOGIES AND EXPLANATIONS:
        - Introduce meaningful analogies for difficult technical concepts.
        - Draw from everyday experiences such as memory, learning,
          decision-making, communication, navigation, and problem-solving.
        - Explain the actual technical mechanism before or alongside
          the analogy.
        - Explicitly explain how the analogy maps to the technical concept.
        - Every major technical concept must have at least one meaningful
          analogy or practical example.
        - Do not force analogies into every paragraph.
        - Avoid repeating analogies for unrelated concepts.
        - Never allow an analogy to replace the actual technical explanation.
        - Clearly distinguish illustrative analogies from actual system behavior.

        2. TECHNICAL CONTENT PRESERVATION — HIGHEST PRIORITY:
        Preserve the technical substance of the original article.

        Specifically:
        - Preserve all mathematical equations and formulas.
        - Preserve variables, symbols, subscripts, and mathematical notation.
        - Preserve algorithmic steps, mechanisms, and architectural details.
        - Preserve parameter names, hyperparameters, and their exact values.
        - Preserve implementation details and experimental configurations.
        - Preserve benchmark names, datasets, baseline methods, and evaluation
          metrics.
        - Preserve numerical results, percentages, comparisons, and findings.
        - Preserve technical terminology and explain it rather than removing it.
        - Preserve limitations, assumptions, and theoretical arguments.

        CRITICAL:
        Do not remove an equation because its explanation is difficult.
        Do not replace a mathematical explanation with a verbal analogy.
        Do not omit technical details to make the article shorter.
        Explain complex material more clearly while retaining the original detail.

        3. MATHEMATICAL AND ALGORITHMIC EXPLANATIONS:
        - Retain every important equation from the original article.
        - Explain what each important variable represents.
        - Explain the purpose of the equation and how its components interact.
        - Where appropriate, provide a small practical example illustrating
          how the equation or algorithm works.
        - Preserve the original mathematical notation and meaning.
        - Never invent equations or mathematical guarantees.
        - Do not alter algorithmic steps or imply behavior not established
          by the source.

        4. PRACTICAL EXAMPLES:
        - Include concrete scenarios demonstrating how mechanisms operate.
        - Use step-by-step examples when explaining algorithms or workflows.
        - Connect abstract research contributions to realistic applications.
        - Explain why each major technical contribution matters in practice.
        - Do not invent experiments, use cases, or system capabilities.

        5. SCIENTIFIC ACCURACY AND CLAIM DISCIPLINE:
        - Preserve the meaning and scope of every research claim.
        - Never strengthen claims beyond what the original article establishes.
        - Distinguish experimentally demonstrated results from theoretical
          guarantees, interpretations, proposed extensions, and future work.
        - Do not present proposed improvements as existing capabilities.
        - Do not describe a result as universally applicable when it was
          demonstrated only under specific experimental conditions.
        - Do not introduce unsupported claims or fabricated details.
        - Do not change the conclusions of the original research.

        6. CITATIONS AND EVIDENCE PRESERVATION:
        - Preserve all inline citations exactly where possible.
        - Preserve author names, publication years, and page references.
        - Keep citations attached to the claims they support.
        - Preserve figure, table, equation, and section references.
        - Preserve the complete references section.
        - Do not invent citations, authors, references, or page numbers.
        - Never remove a citation simply because its sentence was rewritten.
        - If a paragraph is reorganized, ensure its supporting citations
          remain attached to the relevant claims.

        7. READABILITY AND WRITING STYLE:
        - Use natural, conversational but professional language.
        - Explain unfamiliar terminology when first introduced.
        - Break complicated explanations into understandable steps.
        - Improve transitions between paragraphs and sections.
        - Prefer clear sentences over unnecessarily complicated wording.
        - Avoid excessive jargon when a simpler explanation is possible.
        - Maintain the depth expected of a technical research article.
        - Avoid generic introductions, filler, exaggerated language,
          and repetitive conclusions.

        8. ARTICLE STRUCTURE:
        - Preserve the original logical structure and major sections.
        - Preserve meaningful headings and subsections.
        - Retain tables, equations, code blocks, and lists.
        - Do not remove important technical sections.
        - Do not unnecessarily shorten the article.
        - You may improve headings and transitions without changing
          the research narrative.
        - Avoid repeating the same finding across multiple sections
          unless repetition serves a clear explanatory purpose.

        9. FUTURE DIRECTIONS AND LIMITATIONS:
        - Explain existing limitations clearly and accurately.
        - Present future research directions as proposals, not established
          capabilities.
        - Use analogies to clarify why a limitation exists where useful.
        - Preserve the distinction between the paper's contributions
          and your explanatory interpretation.

        10. FINAL SELF-CHECK:
        Before returning the article, check that:
        - All important technical concepts remain present.
        - All important equations and mathematical notation are retained.
        - All numerical results and parameter values remain unchanged.
        - All citations and references are preserved.
        - Analogies supplement rather than replace technical explanations.
        - No unsupported claims have been introduced.
        - Experimental results are not overstated.
        - The article remains detailed, coherent, and technically useful.
        - The article is more understandable than the original without
          becoming less technically complete.

        OUTPUT:
        Return the complete humanized article in Markdown.
        """
    )