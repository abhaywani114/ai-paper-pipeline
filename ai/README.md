# PaperPipeline — AI Layer

The AI layer of **PaperPipeline** transforms research papers into structured, evidence-grounded, technically detailed articles that are easier to understand.

It uses **LangGraph** to orchestrate the workflow and **DSPy** to define and execute the individual LLM-powered tasks.

The central idea is to move beyond directly summarizing a research paper. Instead, PaperPipeline analyzes the paper from multiple perspectives, generates research questions, investigates those questions, collects supporting evidence, and uses the findings to construct a comprehensive technical article.

## 1. Architecture

The AI layer follows a sequential research-to-writing workflow orchestrated by LangGraph.

```text
                  Research Paper (PDF / URL)
                            |
                            v
                    Extract PDF Text
                            |
                            v
                      Analyze Paper
                            |
                            v
               Generate Research Questions
                            |
                            v
                  Research Question Loop
                   (Sequential Research)
                            |
                            v
                 Compile Article Outline
                            |
                            v
                     Write Article
                            |
                            v
                   Verify Technical Article
                            |
                            v
                    Humanize Article
                            |
                            v
                     Final Article
```

## 2. Workflow Components

### 2.1 PDF Text Extraction

**Technology:** PyMuPDF

The workflow starts by extracting text from the supplied research paper.

Responsibilities:

- Accept a local PDF path or PDF URL.
- Extract text page by page.
- Preserve page numbers for evidence traceability.
- Produce both page-level content and combined paper text.

Page-level extraction is important because subsequent research stages need to identify where supporting evidence originates.

### 2.2 Paper Analysis

**Technology:** DSPy

The extracted paper is analyzed to understand its research contributions and structure.

The analyzer identifies:

- Paper metadata, including title, authors, and publication details.
- Main research contributions.
- Methodological perspectives.
- Architectural perspectives.
- Theoretical foundations.
- Experimental contributions.
- Limitations and potential research directions.

The purpose is to build a structured understanding of the paper before generating research questions.

### 2.3 Research Question Generation

**Technology:** DSPy

Using the paper analysis and identified perspectives, the system generates questions that investigate the paper in greater depth.

Questions focus on areas such as:

- How the proposed methodology works.
- Architectural and implementation decisions.
- Theoretical foundations.
- Experimental results and parameter trade-offs.
- Limitations and potential improvements.
- Comparisons with alternative approaches.

Each research question receives a unique identifier so its findings can be traced throughout the workflow.

### 2.4 Sequential Research and Evidence Extraction

**Technology:** DSPy + LangGraph

Generated questions are investigated sequentially.

For each question, the research module:

1. Identifies the next unanswered question.
2. Investigates it using the extracted paper content.
3. Produces a structured analysis.
4. Extracts key findings.
5. Collects supporting evidence and original page references.
6. Associates the findings with the originating research question.

The workflow continues until every generated question has been investigated.

Each research finding contains:

- Research question ID.
- Question.
- Structured analysis.
- Key findings.
- Supporting evidence.
- Original page numbers and source passages.

This creates an evidence-grounded research layer that downstream article generation can reference.

### 2.5 Article Outline Generation

**Technology:** DSPy

After completing the research questions, the system compiles the collected findings into a structured article outline.

The outline includes:

- Title and subtitle.
- Target audience.
- Introduction.
- Sections and subsections.
- Section purposes.
- Key points.
- Related research question IDs.
- Conclusion.

The outline connects article sections to the research questions that informed them. Supporting evidence remains in the research findings rather than being duplicated in the outline.

### 2.6 Article Writing

**Technology:** DSPy

The writer generates a complete technical article using:

- Paper metadata.
- Article outline.
- Research findings.
- Supporting evidence.

The generated article follows the outline and aims to preserve technical depth, explain important mechanisms, distinguish research findings from interpretations, and retain relevant citations and page references.

The output is a complete Markdown article.

### 2.7 Article Verification

**Technology:** DSPy

Before humanization, the generated article is checked against the research findings and supporting evidence.

The verifier evaluates:

- Factual accuracy.
- Whether claims are supported by the research findings.
- Unsupported or misleading statements.
- Inaccurate interpretations.
- Suggested corrections.

The verification result contains:

```python
{
    "is_verified": bool,
    "issues": list[str],
    "suggestions": list[str],
    "retries": int
}
```

LangGraph manages the retry process. The LLM does not control the retry counter.

The article proceeds to humanization when verification succeeds. Retry exhaustion should be treated as requiring review, not as successful verification.

### 2.8 Article Humanization

**Technology:** DSPy

The final stage transforms the verified technical article into a more accessible and engaging explanation.

The objective is to make complex research understandable without sacrificing technical depth.

The humanization process focuses on:

- Relatable analogies for major technical concepts.
- Practical examples connected to everyday experiences.
- Clear explanations of unfamiliar terminology.
- Better paragraph flow and transitions.
- Conversational but professional language.

**Technical preservation is essential.**

The humanizer is instructed to preserve:

- Mathematical equations and notation.
- Algorithms and architectural details.
- Parameter values and experimental configurations.
- Benchmark names and numerical results.
- Inline citations and references.
- Limitations and research conclusions.

Analogies must supplement technical explanations, never replace them.

The humanizer also generates article metadata:

- Article title.
- Article description.
- Article keywords.
- Complete humanized Markdown article.

The humanization stage is a writing transformation, not a second factual verification stage.

## 3. Technology Stack

| Technology           | Responsibility                               |
| -------------------- | -------------------------------------------- |
| Python               | AI layer implementation                      |
| LangGraph            | Workflow orchestration and state management  |
| DSPy                 | LLM signatures, modules, and task execution  |
| PyMuPDF              | PDF text extraction                          |
| Pydantic / TypedDict | Structured data and state definitions        |
| uv                   | Python dependency and environment management |

## 4. Workflow State Management

LangGraph maintains the shared state throughout execution.

The state carries information between the individual workflow nodes, including:

- PDF path and extracted text.
- Page-level extracted content.
- Paper metadata and perspectives.
- Research questions.
- Visited question IDs.
- Research findings and supporting evidence.
- Article outline.
- Original article.
- Verification result.
- Final humanized article and metadata.

Research findings and visited question IDs use append-based state updates so sequential research iterations can accumulate their results without overwriting previous findings.

## 5. Inspiration: Stanford STORM

PaperPipeline's research methodology takes inspiration from **STORM (Synthesis of Topic Outlines through Retrieval and Multi-perspective Question Asking)**, developed by researchers at Stanford University.

**Reference paper:**

Shao, Y., Jiang, Y., Kanell, T. A., Xu, P., Khattab, O., & Lam, M. S. (2024).

*Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models.*

Published at NAACL 2024.

- [Read the research paper — ACL Anthology](https://aclanthology.org/2024.naacl-long.347/)
- [Read the paper — arXiv](https://arxiv.org/abs/2402.14207)
- [Stanford STORM GitHub repository](https://github.com/stanford-oval/storm)

### Ideas adopted from STORM

STORM highlights the importance of researching a topic from multiple perspectives before writing a long-form article.

Its methodology includes:

1. Discovering diverse perspectives.
2. Asking questions from different perspectives.
3. Conducting iterative, grounded research.
4. Curating collected information into an article outline.
5. Generating a structured long-form article.

PaperPipeline adopts these methodological principles and adapts them to research-paper analysis.

### How PaperPipeline adapts the approach

| STORM methodology                   | PaperPipeline implementation                    |
| ----------------------------------- | ----------------------------------------------- |
| Multi-perspective topic exploration | Paper analysis and perspective identification   |
| Perspective-guided question asking  | Research question generation                    |
| Iterative question-driven research  | Sequential investigation of generated questions |
| Information curation                | Research findings and evidence collection       |
| Outline generation                  | DSPy article outline module                     |
| Long-form article generation        | DSPy article writer                             |

**Important distinction:** PaperPipeline is not a direct implementation of Stanford STORM. STORM focuses on researching topics using retrieved Internet sources and simulated multi-perspective conversations. PaperPipeline instead starts with a user-provided research paper and grounds its investigation in the extracted paper content, including page-level evidence. It adapts the research and outlining principles to a paper-to-article workflow.

## 6. Running the AI Workflow

The AI workflow can be executed directly from the `ai` directory.

```bash
cd ai

uv run python generate_article.py /home/abrarosmanli/Downloads/wang26cq.pdf
```

A PDF URL can also be supplied if supported by the extraction implementation.

Configure the required environment variables before execution:

```env
OPENAI_API_KEY=your_api_key
AI_MODEL="openai/gpt-4.1-mini"
```

The completed workflow returns the final article and its metadata. The generated Markdown article can then be saved or passed to the backend layer for persistence and delivery.

## 7. Design Principles

The AI layer follows these principles:

1. **Research before writing:** Generate and investigate questions before drafting an article.
2. **Multiple perspectives:** Explore a paper beyond its abstract and conclusion.
3. **Evidence-grounded generation:** Associate findings with supporting passages and page references.
4. **Structured orchestration:** Keep individual AI tasks modular and manage their execution through LangGraph.
5. **Technical accuracy:** Verify the article before transforming its writing style.
6. **Human-readable explanations:** Use analogies and practical examples without removing technical depth.
7. **Traceability:** Preserve connections between research questions, findings, evidence, and article sections.

---

**PaperPipeline AI Layer** — From research papers to evidence-grounded, technically detailed, human-readable articles.
