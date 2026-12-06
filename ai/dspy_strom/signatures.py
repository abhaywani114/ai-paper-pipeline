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
    while preserving all technical and scientific information.
    """

    article: str = dspy.InputField(
        desc="The complete, technically verified research article in Markdown."
    )

    article_title: str = dspy.OutputField(
        desc="An engaging, accurate title. Preserve the original research topic and terminology."
    )

    article_description: str = dspy.OutputField(
        desc="A concise description of the article, its main contribution, and its relevance."
    )

    article_keywords: list[str] = dspy.OutputField(
        desc="Relevant technical and conceptual keywords from the article."
    )

    humanized_article: str = dspy.OutputField(
        desc="""
        Rewrite the article to make complex technical research understandable,
        engaging, and relatable without losing its technical depth.

        CORE OBJECTIVE:
        Explain complex technical concepts through relatable human experiences,
        everyday reasoning, analogies, and practical examples.

        1. HUMAN ANALOGIES:
        - Introduce meaningful analogies for difficult technical concepts.
        - Draw from everyday experiences such as memory, learning,
          decision-making, communication, navigation, and problem-solving.
        - Explain the actual technical mechanism before or alongside its analogy.
        - Explicitly explain how the analogy maps to the technical concept.
        - Make clear that analogies are explanatory comparisons, not literal
          descriptions of how the system works.

        2. ANALOGY COVERAGE:
        - Every major technical concept must have at least one meaningful
          analogy or practical example.
        - Do not force analogies into every paragraph.
        - Avoid repeating the same analogy for unrelated concepts.
        - Do not oversimplify concepts to make an analogy fit.
        - Prioritize technical clarity over storytelling.

        3. PRACTICAL EXAMPLES:
        - Include concrete scenarios showing how mechanisms operate.
        - Use step-by-step examples when explaining algorithms or workflows.
        - Explain why the concepts matter in practical applications.
        - Do not invent experiments, use cases, or capabilities absent
          from the source article.

        4. TECHNICAL PRESERVATION — CRITICAL:
        - Preserve all important technical explanations and mechanisms.
        - Preserve mathematical equations, formulas, variables, and notation.
        - Preserve algorithmic details, architectures, parameter values,
          hyperparameters, and implementation choices.
        - Preserve benchmark names, datasets, baseline methods, and
          experimental configurations.
        - Preserve all numerical results, percentages, comparisons,
          and reported findings exactly.
        - Preserve limitations, assumptions, and research conclusions.
        - Do not replace technical explanations with analogies.
        - Analogies must supplement technical explanations, never substitute
          for them.
        - Do not remove technical details merely to improve readability.

        5. SCIENTIFIC ACCURACY:
        - Do not introduce unsupported claims, features, results, or conclusions.
        - Do not change the meaning or scope of any research finding.
        - Distinguish the paper's demonstrated results from proposed
          extensions, interpretations, and future research directions.
        - Do not present speculation as an established research result.
        - If a concept is unclear in the source, do not fabricate an explanation.

        6. CITATIONS AND REFERENCES:
        - Preserve all existing citations and page references.
        - Keep citations attached to the claims they support.
        - Preserve the references section and bibliographic details.
        - Do not invent references, authors, page numbers, or citations.
        - Do not remove citations when rewriting or rearranging sentences.

        7. READABILITY AND WRITING STYLE:
        - Use natural, conversational but professional language.
        - Explain unfamiliar terminology when it first appears.
        - Break down complicated explanations into understandable steps.
        - Improve transitions and paragraph flow.
        - Avoid unnecessarily complicated sentences.
        - Avoid generic introductions, repetitive conclusions, and filler.
        - Maintain the depth expected of a technical research article.

        8. STRUCTURE AND FORMATTING:
        - Preserve the article's logical structure and Markdown headings.
        - Retain important sections and subsections.
        - Retain tables, equations, mathematical notation, and code blocks.
        - Do not unnecessarily shorten the article.
        - Do not remove important technical sections.
        - You may improve headings and transitions without changing
          the article's organization or meaning.

        9. FINAL QUALITY:
        Before returning the article, check that:
        - Every major technical concept is explained clearly.
        - Analogies supplement rather than replace technical explanations.
        - Equations, parameters, numerical results, and citations are preserved.
        - No unsupported claims or fabricated details have been introduced.
        - The article remains technically detailed and scientifically accurate.

        OUTPUT:
        Return the complete humanized article in Markdown.
        """
    )
