def format_research_response(state: dict) -> str:
    lines = [
        f"**Answer:** {state.get('final_answer', '')}",
        f"\n**Confidence:** {state.get('confidence', 0):.0%}",
        f"**Fact-Check Score:** {state.get('fact_check_score', 0):.0%}",
        f"**Agents Used:** {' → '.join(state.get('agents_used', []))}",
    ]
    if state.get("citations"):
        lines.append("\n**Sources:**")
        for c in state["citations"]:
            page = f" p.{c['page']}" if c.get("page") else ""
            lines.append(f"  - {c['source']}{page} (relevance: {c.get('relevance', 0):.2f})")
    return "\n".join(lines)
