import logging
import re
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from app.agents.state import ResearchState
from app.core.config import settings

logger = logging.getLogger(__name__)

FACT_CHECK_PROMPT = PromptTemplate.from_template("""
You are a fact-checking agent. Review the summary below against the source material.

Summary to fact-check:
{summary}

Source material:
{sources}

Tasks:
1. Identify any claims in the summary that are NOT supported by the source material
2. Assign a confidence score from 0.0 to 1.0 (1.0 = fully supported)
3. List any unsupported or questionable claims

Respond in EXACTLY this format:
SCORE: <float between 0.0 and 1.0>
FLAGGED: <comma-separated list of flagged claims, or 'none'>
""")

def fact_checker_agent(state: ResearchState) -> ResearchState:
    """Cross-validates the summary against retrieved source material."""
    logger.info("Fact-checker agent running")

    llm = ChatOpenAI(
        model=settings.llm_model,
        openai_api_key=settings.openai_api_key,
        temperature=0.0,
    )

    all_sources = "\n\n".join(
        [c["text"] for c in state["retrieved_chunks"]] +
        [r.get("content", "") for r in state["web_results"]]
    ) or "No source material available."

    prompt = FACT_CHECK_PROMPT.format(
        summary=state["summary"],
        sources=all_sources[:4000],  # limit context size
    )

    response = llm.invoke(prompt).content.strip()

    # Parse response
    score = 0.8
    flagged = []

    for line in response.splitlines():
        if line.startswith("SCORE:"):
            try:
                score = float(line.replace("SCORE:", "").strip())
            except ValueError:
                score = 0.8
        elif line.startswith("FLAGGED:"):
            raw = line.replace("FLAGGED:", "").strip()
            if raw.lower() != "none":
                flagged = [f.strip() for f in raw.split(",")]

    logger.info(f"Fact-check score: {score}, flagged claims: {len(flagged)}")

    return {
        **state,
        "fact_check_score": score,
        "flagged_claims": flagged,
        "agents_used": ["fact_checker"],
    }
