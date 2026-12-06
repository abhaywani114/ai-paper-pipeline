from dotenv import load_dotenv
import dspy
import os

load_dotenv()
lm = dspy.LM(
    "openai/gpt-4.1-mini",
    api_key=os.getenv("OPENAI_API_KEY")
)

dspy.configure(lm=lm)