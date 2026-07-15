"""Starter code for the monitoring homework.

Sets up the text-search RAG from homework 1 and a shared OpenAI client.
"""

import json
import os
from pathlib import Path

from gitsource import GithubRepositoryDataReader
from minsearch import Index
from openai import OpenAI

from rag_helper import RAGBase

COMMIT = "8c1834d"
CACHE_FILE = Path("documents.json")

# --- Load the course lessons (same as HW1, HW2, HW4) ---
if CACHE_FILE.exists():
    with open(CACHE_FILE) as f:
        documents = json.load(f)
else:
    reader = GithubRepositoryDataReader(
        repo_owner="DataTalksClub",
        repo_name="llm-zoomcamp",
        commit_id=COMMIT,
        allowed_extensions={"md"},
        filename_filter=lambda path: "/lessons/" in path,
    )
    documents = [file.parse() for file in reader.read()]
    with open(CACHE_FILE, "w") as f:
        json.dump(documents, f)

index = Index(text_fields=["content"], keyword_fields=["filename"])
index.fit(documents)

# client = OpenAI()
# client = OpenAI(
#     api_key="ollama",
#     base_url="http://localhost:11434/v1",
# )
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY", ""),
    base_url="https://openrouter.ai/api/v1",
)

rag = RAGBase(index=index, llm_client=client, model="granite4.1:3b")

if __name__ == "__main__":
    query = "How does the agentic loop keep calling the model until it stops?"
    answer = rag.rag(query)
    print(answer)
