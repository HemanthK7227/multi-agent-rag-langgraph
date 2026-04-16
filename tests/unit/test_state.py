import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))
from app.agents.state import ResearchState

def test_state_has_required_keys():
    state: ResearchState = {
        "query": "test query",
        "retrieved_chunks": [],
        "web_results": [],
        "summary": "",
        "fact_check_score": 0.0,
        "flagged_claims": [],
        "final_answer": "",
        "citations": [],
        "agents_used": [],
        "confidence": 0.0,
        "use_web_search": False,
        "error": None,
    }
    assert state["query"] == "test query"
    assert isinstance(state["agents_used"], list)
    assert state["fact_check_score"] == 0.0
