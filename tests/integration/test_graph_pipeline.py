import os, pytest
pytestmark = pytest.mark.skipif(
    os.environ.get("INTEGRATION_TEST") != "1",
    reason="Requires OpenAI key and FAISS index"
)

def test_full_pipeline():
    from app.services.graph import run_research
    result = run_research("What is RAG?", use_web_search=False)
    assert "final_answer" in result
    assert "citations" in result
    assert "confidence" in result
    assert len(result["agents_used"]) == 4
