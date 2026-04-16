import logging
from langgraph.graph import StateGraph, END
from app.agents.state import ResearchState
from app.agents.retriever_agent import retriever_agent
from app.agents.summarizer_agent import summarizer_agent
from app.agents.fact_checker_agent import fact_checker_agent
from app.agents.citation_agent import citation_agent

logger = logging.getLogger(__name__)

def build_graph() -> StateGraph:
    """Build and compile the LangGraph multi-agent research pipeline."""
    graph = StateGraph(ResearchState)

    # Add agent nodes
    graph.add_node("retriever", retriever_agent)
    graph.add_node("summarizer", summarizer_agent)
    graph.add_node("fact_checker", fact_checker_agent)
    graph.add_node("citation", citation_agent)

    # Define edges — linear pipeline
    graph.set_entry_point("retriever")
    graph.add_edge("retriever", "summarizer")
    graph.add_edge("summarizer", "fact_checker")
    graph.add_edge("fact_checker", "citation")
    graph.add_edge("citation", END)

    return graph.compile()

# Singleton compiled graph
_graph = None

def get_graph():
    global _graph
    if _graph is None:
        _graph = build_graph()
        logger.info("LangGraph research pipeline compiled")
    return _graph

def run_research(query: str, use_web_search: bool = True) -> dict:
    """Run the full multi-agent research pipeline for a query."""
    graph = get_graph()

    initial_state: ResearchState = {
        "query": query,
        "retrieved_chunks": [],
        "web_results": [],
        "summary": "",
        "fact_check_score": 0.0,
        "flagged_claims": [],
        "final_answer": "",
        "citations": [],
        "agents_used": [],
        "confidence": 0.0,
        "use_web_search": use_web_search,
        "error": None,
    }

    logger.info(f"Starting research pipeline for: '{query}'")
    final_state = graph.invoke(initial_state)
    logger.info(f"Pipeline complete. Agents used: {final_state['agents_used']}")
    return final_state
