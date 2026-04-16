"""Evaluate agent pipeline response quality."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.services.graph import run_research

TEST_QUERIES = [
    "What is retrieval augmented generation?",
    "How does LangGraph differ from LangChain?",
]

def main():
    for query in TEST_QUERIES:
        print(f"\nQuery: {query}")
        result = run_research(query, use_web_search=False)
        print(f"Confidence: {result['confidence']:.2f}")
        print(f"Fact-check: {result['fact_check_score']:.2f}")
        print(f"Agents: {' → '.join(result['agents_used'])}")
        print(f"Answer preview: {result['final_answer'][:200]}...")

if __name__ == "__main__":
    main()
