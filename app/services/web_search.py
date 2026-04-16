import logging
from app.core.config import settings

logger = logging.getLogger(__name__)

class WebSearchService:
    def search(self, query: str, max_results: int = 3) -> list[dict]:
        """Search the web using Tavily API."""
        if not settings.tavily_api_key:
            logger.warning("TAVILY_API_KEY not set — skipping web search")
            return []
        try:
            from tavily import TavilyClient
            client = TavilyClient(api_key=settings.tavily_api_key)
            response = client.search(query=query, max_results=max_results)
            results = []
            for r in response.get("results", []):
                results.append({
                    "url": r.get("url", ""),
                    "title": r.get("title", ""),
                    "content": r.get("content", ""),
                })
            logger.info(f"Web search returned {len(results)} results")
            return results
        except Exception as e:
            logger.error(f"Web search failed: {e}")
            return []
