# LLM Zoomcamp Homework 5: Monitoring

Monitoring and observability for RAG applications using OpenTelemetry.

## Features

- **Tracing**: Custom span instrumentation for RAG pipeline (search, LLM, rag)
- **SQLite Exporter**: Persists traces to SQLite database for analysis
- **Metrics**: Tracks input/output tokens, span durations, and costs

## Usage

```python
from starter import index, client
from rag_helper import RAGBase

rag = RAGTraced(index=index, llm_client=client, model="your-model")
answer = rag.rag("your query")
```

Query traces from SQLite:

```python
import sqlite3
conn = sqlite3.connect("traces.db")
for row in conn.execute("SELECT * FROM spans"):
    print(row)
```
