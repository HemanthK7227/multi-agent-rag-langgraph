import logging
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from app.agents.state import ResearchState
from app.core.config import settings

logger = logging.getLogger(__name__)

SUMMARIZER_PROMPT = PromptTemplate.from_template("""
You are a research summarizer. Given the following retrieved content, produce a
clear, structured summary that directly answers the research query.

Research Query: {query}

Retrieved Document Chunks:
{doc_chunks}

Web Search Results:
{web_results}

Instructions:
- Synthesize information from ALL sources
- Preserve key facts, numbers, and findings
- Structure your summary with clear points
- Be objective and comprehensive
- Keep it under 400 words

Summary:
""")

def summarizer_agent(state: ResearchState) -> ResearchState:
    """Summarizes retrieved content into a structured research summary."""
    logger.info("Summarizer agent running")

    llm = ChatOpenAI(
        model=settings.llm_model,
        openai_api_key=settings.openai_api_key,
        temperature=0.1,
    )

    doc_text = "\n\n".join(
        f"[{c.get('metadata', {}).get('document', 'doc')} p.{c.get('metadata', {}).get('page', '?')}]\n{c['text']}"
        for c in state["retrieved_chunks"]
    ) or "No document chunks available."

    web_text = "\n\n".join(
        f"[Web: {r.get('url', 'N/A')}]\n{r.get('content', '')}"
        for r in state["web_results"]
    ) or "No web results available."

    prompt = SUMMARIZER_PROMPT.format(
        query=state["query"],
        doc_chunks=doc_text,
        web_results=web_text,
    )

    summary = llm.invoke(prompt).content.strip()
    logger.info("Summarizer agent complete")

    return {
        **state,
        "summary": summary,
        "agents_used": ["summarizer"],
    }
