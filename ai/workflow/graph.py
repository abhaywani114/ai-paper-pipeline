import os
import random
import json
import re
import sys

from langgraph.graph import StateGraph, START, END
from workflow.state import PaperPipelineState
from workflow.nodes import (
    extract_pdf_text,
    analyze_paper,
    generate_research_questions,
    if_article_verified,
    research_and_analyze,
    compile_article_outline,
    write_article,
    verify_article,
    humanize_article,
    if_all_questions_visited
)

graph = StateGraph(PaperPipelineState)

graph.add_node("extract_pdf_text", extract_pdf_text)
graph.add_node("analyze_paper", analyze_paper)
graph.add_node("generate_research_questions", generate_research_questions)
graph.add_node("research_and_analyze", research_and_analyze)
graph.add_node("compile_article_outline", compile_article_outline)
graph.add_node("write_article", write_article)
graph.add_node("verify_article", verify_article)
graph.add_node("humanize_article", humanize_article)


graph.add_edge(START, "extract_pdf_text")
graph.add_edge("extract_pdf_text", "analyze_paper")
graph.add_edge("analyze_paper", "generate_research_questions")

graph.add_edge("generate_research_questions", "research_and_analyze")

graph.add_conditional_edges(
    "research_and_analyze",
    if_all_questions_visited,
    {
        "Continue": "research_and_analyze",
        "Complete": "compile_article_outline"
    }
)

graph.add_edge("compile_article_outline", "write_article")
graph.add_edge("write_article", "verify_article")

graph.add_conditional_edges(
    "verify_article",
    if_article_verified,
    {
        "Continue": "write_article",
        "Complete": "humanize_article"
    }
)

graph.add_edge("humanize_article", END)

app = graph.compile()

result  = app.invoke({
    "pdf_path": sys.argv[1],
})


os.makedirs("logs", exist_ok=True)
os.makedirs("output", exist_ok=True)

file = f"logs/result-{random.randint(1000, 9999)}.log"
with open(file, "w", encoding="utf-8") as f:
    res = {k: v for k, v in result.items() if k != "paper_text"}
    json.dump(res, f, indent=4, ensure_ascii=False, default=str)

title = result["paper_metadata"]["title"]
filename = re.sub(r'[^\w\-]', '-', title).strip("-")

article_file = f"output/{filename}.md"

with open(article_file, "w", encoding="utf-8") as f:
    f.write(result["final_article"]["markdown"])
    
print("\n\nWorkflow completed successfully.")