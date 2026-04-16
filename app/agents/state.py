from typing import TypedDict, List, Optional, Annotated
import operator

class ResearchState(TypedDict):
    """Shared state passed between all agents in the LangGraph pipeline."""
    query: str
    retrieved_chunks: List[dict]
    web_results: List[dict]
    summary: str
    fact_check_score: float
    flagged_claims: List[str]
    final_answer: str
    citations: List[dict]
    agents_used: Annotated[List[str], operator.add]
    confidence: float
    use_web_search: bool
    error: Optional[str]
