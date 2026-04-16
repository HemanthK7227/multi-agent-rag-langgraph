import logging
from app.agents.state import ResearchState
from app.services.vector_store import VectorStore
from app.services.web_search import WebSearchService
from app.core.config import settings

logger = logging.getLogger(__name__)

vector_store = VectorStore()
web_search = WebSearchService()

def retriever_agent(state: ResearchState) -> ResearchState:
    """Retrieves relevant chunks from vector store and optionally the web."""
    logger.info(f"Retriever agent running for query: '{state['query']}'")

    # Vector store retrieval
    chunks = vector_store.similarity_search(state["query"], top_k=settings.top_k_chunks)
    logger.info(f"Retrieved {len(chunks)} chunks from vector store")

    # Optional web search
    web_results = []
    if state.get("use_web_search", True):
        web_results = web_search.search(state["query"], max_results=3)
        logger.info(f"Retrieved {len(web_results)} web results")

    return {
        **state,
        "retrieved_chunks": chunks,
        "web_results": web_results,
        "agents_used": ["retriever"],
    }
