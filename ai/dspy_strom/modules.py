import dspy

from dspy_strom.config import lm
from dspy_strom.signatures import (
    AnalyzePaper,
    GenerateResearchQuestions,
    HumanizeArticle,
    ResearchQuestion,
    CompileArticleOutline,
    VerifyArticle,
    WriteArticle
)


class PaperAnalyzer(dspy.Module):

    def __init__(self):
        super().__init__()
        self.analyzer = dspy.ChainOfThought(AnalyzePaper)

    def forward(self, paper_text: str):
        return self.analyzer(paper_text=paper_text)


class ResearchQuestionGenerator(dspy.Module):

    def __init__(self):
        super().__init__()
        self.generator = dspy.ChainOfThought(
            GenerateResearchQuestions
        )

    def forward(self, paper_metadata: dict, perspectives: list):
        return self.generator(
            paper_metadata=paper_metadata,
            perspectives=perspectives
        )


class ResearchAnalyzer(dspy.Module):

    def __init__(self):
        super().__init__()
        self.analyzer = dspy.ChainOfThought(ResearchQuestion)

    def forward(self, paper_pages: list, question: str):
        return self.analyzer(
            paper_pages=paper_pages,
            question=question
        )

class ArticleOutlineCompiler(dspy.Module):
    def __init__(self):
        super().__init__()
        self.compiler = dspy.ChainOfThought(
            CompileArticleOutline  
        )

    def forward(
        self,
        paper_metadata,
        paper_perspectives,
        research_findings
    ):
        return self.compiler(
            paper_metadata=paper_metadata,
            paper_perspectives=paper_perspectives,
            research_findings=research_findings
        )

class ArticleWriter(dspy.Module):
    def __init__(self):
        super().__init__()
        self.writer = dspy.Predict(WriteArticle)

    def forward(
        self,
        paper_metadata,
        article_outline,
        research_findings
    ):
        return self.writer(
            paper_metadata=paper_metadata,
            article_outline=article_outline,
            research_findings=research_findings
        )

class ArticleVerifier(dspy.Module):
    def __init__(self):
        super().__init__()
        self.verifier = dspy.Predict(VerifyArticle)

    def forward(self, article, research_findings):
        return self.verifier(
            article=article,
            research_findings=research_findings
        )

class ArticleHumanizer(dspy.Module):
    def __init__(self):
        super().__init__()

        self.humanizer = dspy.Predict(
            HumanizeArticle
        )

    def forward(self, article: str):
        return self.humanizer(
            article=article
        )