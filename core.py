import os
from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()
MODEL = os.getenv("ADAPTION_MODEL", "qwen3.5-397b")
RULES = ("You are a help desk for a hackathon. Answer in at most 3 sentences. "
         "If you do not know the answer, say so. Never guess dates or amounts.")


def ask(question: str, grounded: bool = True) -> str:
    extra = {}
    if grounded:
        extra["tools"] = [{"type": "file_search",
                           "dataset_ids": [os.environ["DATASET_ID"]]}]
    reply = Adaption().responses.create(
        model=MODEL, instructions=RULES, input=question, **extra)
    return reply.output_text
