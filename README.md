# Multi-Agent Research Assistant (LangGraph)

> A production-grade multi-agent RAG system using LangGraph where specialized agents collaborate to answer complex research questions — with web search, document retrieval, fact-checking, and citation generation.

Built by **Hemanth Kumar** | Machine Learning Engineer

---

## Overview

Ask complex research questions like:

- *"What are the latest advancements in transformer architectures for healthcare?"*
- *"Compare RAG vs fine-tuning approaches for enterprise LLM applications"*
- *"Summarize the key findings on reinforcement learning from human feedback"*

Four specialized agents collaborate in a LangGraph state machine:

| Agent | Role |
|---|---|
| Retriever Agent | Fetches relevant chunks from vector store + web |
| Summarizer Agent | Condenses retrieved content into key points |
| Fact-Checker Agent | Cross-validates claims across multiple sources |
| Citation Agent | Formats final answer with proper source citations |

---

## Architecture

```
User Query
    │
    ▼
┌─────────────────────────────────────┐
│         LangGraph State Machine      │
│                                     │
│  ┌──────────┐    ┌───────────────┐  │
│  │Retriever │───▶│  Summarizer   │  │
│  │  Agent   │    │    Agent      │  │
│  └──────────┘    └───────┬───────┘  │
│                          │          │
│                  ┌───────▼───────┐  │
│                  │ Fact-Checker  │  │
│                  │    Agent      │  │
│                  └───────┬───────┘  │
│                          │          │
│                  ┌───────▼───────┐  │
│                  │   Citation    │  │
│                  │    Agent      │  │
│                  └───────────────┘  │
└─────────────────────────────────────┘
    │
    ▼
Final Answer + Citations + Confidence Score
```

---

## Folder Structure

```
multi-agent-rag-langgraph/
│
├── app/
│   ├── main.py                          # FastAPI entry point
│   ├── api/
│   │   ├── routes.py                    # /research, /ingest, /health
│   │   └── schemas.py                   # Pydantic request/response models
│   ├── core/
│   │   ├── config.py                    # Settings via .env
│   │   └── logging.py                   # Structured logging
│   ├── models/
│   │   └── embeddings.py                # Embedding model wrapper
│   ├── agents/
│   │   ├── state.py                     # LangGraph shared state definition
│   │   ├── retriever_agent.py           # Web + vector store retrieval
│   │   ├── summarizer_agent.py          # Content summarization
│   │   ├── fact_checker_agent.py        # Cross-source fact validation
│   │   └── citation_agent.py            # Citation formatting
│   ├── services/
│   │   ├── graph.py                     # LangGraph graph builder & runner
│   │   ├── vector_store.py              # FAISS vector store
│   │   ├── document_loader.py           # PDF/text document ingestion
│   │   └── web_search.py               # Tavily web search integration
│   └── utils/
│       ├── chunker.py                   # Text chunking utilities
│       └── formatter.py                 # Response formatting helpers
│
├── data/
│   ├── documents/                       # Drop research PDFs here
│   └── processed/                       # FAISS index files
│
├── scripts/
│   ├── ingest_documents.py              # CLI: ingest PDFs into vector store
│   └── evaluate_agents.py              # Evaluate agent response quality
│
├── tests/
│   ├── unit/
│   │   ├── test_state.py
│   │   └── test_fact_checker.py
│   └── integration/
│       └── test_graph_pipeline.py
│
├── notebooks/
│   └── exploration.ipynb
│
├── docs/
│   └── architecture.md
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

---

## Tech Stack

| Layer | Tool |
|---|---|
| Agent Orchestration | LangGraph |
| LLM | OpenAI GPT-4o / Anthropic Claude |
| Embeddings | text-embedding-3-small |
| Vector Store | FAISS |
| Web Search | Tavily Search API |
| RAG Framework | LangChain |
| API | FastAPI + Uvicorn |
| Memory | LangGraph persistent state |
| Testing | Pytest |

---

## Quickstart

### 1. Clone and install

```bash
git clone https://github.com/hemanthkumar/multi-agent-rag-langgraph.git
cd multi-agent-rag-langgraph
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Add OPENAI_API_KEY and TAVILY_API_KEY
```

### 3. Ingest research documents (optional)

```bash
# Drop PDFs into data/documents/
python scripts/ingest_documents.py --input data/documents/
```

### 4. Run the API

```bash
python -m uvicorn app.main:app --reload --port 8000
```

### 5. Ask a research question

```bash
curl -X POST http://localhost:8000/api/v1/research \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the latest advancements in RAG systems?", "use_web_search": true}'
```

Response:
```json
{
  "answer": "Recent advancements in RAG systems include...",
  "citations": [
    {"source": "arxiv_paper.pdf", "page": 3, "relevance": 0.92},
    {"source": "web: arxiv.org/abs/...", "relevance": 0.88}
  ],
  "fact_check_score": 0.94,
  "agents_used": ["retriever", "summarizer", "fact_checker", "citation"],
  "confidence": 0.91
}
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/v1/research | Submit a research query |
| POST | /api/v1/ingest | Upload and index a PDF |
| GET | /api/v1/health | Health check |
| GET | /docs | Swagger UI |

---

## Agent Details

### Retriever Agent
- Queries FAISS vector store for relevant document chunks
- Optionally queries Tavily Search API for live web results
- Returns top-K chunks with source metadata

### Summarizer Agent
- Receives retrieved chunks from Retriever
- Produces a concise, structured summary
- Preserves key facts and figures

### Fact-Checker Agent
- Cross-validates claims in the summary against retrieved sources
- Assigns a fact-check confidence score (0-1)
- Flags any unverified claims

### Citation Agent
- Formats the verified summary with inline citations
- Produces a final answer with source references
- Structures output for API response

---

## Environment Variables

```env
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...
FAISS_INDEX_PATH=data/processed/faiss_index
EMBEDDING_MODEL=text-embedding-3-small
LLM_MODEL=gpt-4o
TOP_K_CHUNKS=5
USE_WEB_SEARCH=true
MAX_ITERATIONS=3
```

---

## Get Tavily API Key (Free)

1. Go to https://tavily.com
2. Sign up for free (1000 searches/month free tier)
3. Copy your API key and add to .env

---

## Roadmap

- [ ] Add streaming responses via Server-Sent Events
- [ ] Persistent conversation memory across sessions (Redis)
- [ ] Deploy agent graph to AWS Lambda
- [ ] Add AutoGen multi-agent alternative implementation
- [ ] Support for multi-turn research conversations
- [ ] Add evaluation with RAGAS framework

---

## License

MIT License

---

*Directly showcases LangGraph and multi-agent orchestration skills for enterprise AI systems.*
