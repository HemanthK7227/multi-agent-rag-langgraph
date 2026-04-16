from fastapi import APIRouter, UploadFile, File, HTTPException
from app.api.schemas import ResearchRequest, ResearchResponse, IngestResponse
from app.services.graph import run_research
import tempfile, os, logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/research", response_model=ResearchResponse)
async def research(request: ResearchRequest):
    """Run the multi-agent research pipeline on a query."""
    try:
        result = run_research(
            query=request.query,
            use_web_search=request.use_web_search,
        )
        return ResearchResponse(
            answer=result["final_answer"],
            citations=result["citations"],
            fact_check_score=result["fact_check_score"],
            confidence=result["confidence"],
            agents_used=result["agents_used"],
            query=request.query,
        )
    except Exception as e:
        logger.error(f"Research pipeline failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/ingest", response_model=IngestResponse)
async def ingest(file: UploadFile = File(...)):
    """Upload and index a PDF document."""
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files supported")
    contents = await file.read()
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
        tmp.write(contents)
        tmp_path = tmp.name
    try:
        from app.services.document_loader import DocumentLoader
        loader = DocumentLoader()
        count = loader.ingest_file(tmp_path)
        return IngestResponse(status="success", chunks_indexed=count, document=file.filename)
    finally:
        os.unlink(tmp_path)
