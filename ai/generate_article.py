
import json
import os
from random import random
import re
import sys
from workflow.graph import invoke_workflow


result  = invoke_workflow(sys.argv[1])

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