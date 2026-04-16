import logging
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from app.agents.state import ResearchState
from app.core.config import settings

logger = logging.getLogger(__name__)

CITATION_PROMPT = PromptTemplate.from_template("""
You are a citation agent. Take the verified research summary and produce a
polished final answer with inline citations.

Research Query: {query}
Verified Summary: {summary}
Fact-Check Score: {fact_check_score}
Flagged Claims (avoid these): {flagged_claims}

Source documents used:
{sources}

Instructions:
- Write a clear, well-structured final answer
- Add inline citations like [Source: document_name, p.X] where relevant
- If fact-check score is below 0.7, add a disclaimer
- Do NOT include flagged/unverified claims
- Keep it professional and concise

Final Answer:
""")

def citation_agent(state: ResearchState) -> ResearchState:
    """Produces the final cited answer from the verified summary."""
    logger.info("Citation agent running")

    llm = ChatOpenAI(
        model=settings.llm_model,
        openai_api_key=settings.openai_api_key,
        temperature=0.2,
    )

    sources_text = "\n".join(
        f"- {c.get('metadata', {}).get('document', 'Unknown')} p.{c.get('metadata', {}).get('page', '?')}"
        for c in state["retrieved_chunks"]
    ) + "\n".join(
        f"- Web: {r.get('url', 'N/A')}"
        for r in state["web_results"]
    ) or "No sources available."

    prompt = CITATION_PROMPT.format(
        query=state["query"],
        summary=state["summary"],
        fact_check_score=state["fact_check_score"],
        flagged_claims=", ".join(state["flagged_claims"]) or "none",
        sources=sources_text,
    )

    final_answer = llm.invoke(prompt).content.strip()

    # Build structured citations
    citations = []
    for chunk in state["retrieved_chunks"]:
        meta = chunk.get("metadata", {})
        citations.append({
            "source": meta.get("document", "Unknown"),
            "page": meta.get("page"),
            "relevance": round(chunk.get("similarity_score", 0.0), 3),
        })
    for result in state["web_results"]:
        citations.append({
            "source": f"web: {result.get('url', 'N/A')}",
            "page": None,
            "relevance": 0.85,
        })

    confidence = round(
        (state["fact_check_score"] * 0.6) +
        (min(len(state["retrieved_chunks"]) / 5, 1.0) * 0.4),
        2,
    )

    logger.info("Citation agent complete")

    return {
        **state,
        "final_answer": final_answer,
        "citations": citations,
        "confidence": confidence,
        "agents_used": ["citation"],
    }
