from pydantic import BaseModel, Field
from typing import List, Optional

class ResearchRequest(BaseModel):
    query: str = Field(..., min_length=5, max_length=1000)
    use_web_search: bool = Field(default=True)

class CitationItem(BaseModel):
    source: str
    page: Optional[int] = None
    relevance: float

class ResearchResponse(BaseModel):
    answer: str
    citations: List[CitationItem]
    fact_check_score: float
    confidence: float
    agents_used: List[str]
    query: str

class IngestResponse(BaseModel):
    status: str
    chunks_indexed: int
    document: str
