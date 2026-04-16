import fitz
import logging
from pathlib import Path
from app.utils.chunker import chunk_text
from app.services.vector_store import VectorStore

logger = logging.getLogger(__name__)

class DocumentLoader:
    def __init__(self):
        self.vector_store = VectorStore()

    def load_pdf(self, file_path: str) -> list[dict]:
        doc = fitz.open(file_path)
        pages = []
        for i, page in enumerate(doc):
            text = page.get_text()
            if text.strip():
                pages.append({
                    "text": text,
                    "metadata": {
                        "document": Path(file_path).name,
                        "page": i + 1,
                    }
                })
        doc.close()
        return pages

    def ingest_file(self, file_path: str) -> int:
        pages = self.load_pdf(file_path)
        chunks = []
        for page in pages:
            chunks.extend(chunk_text(page["text"], metadata=page["metadata"]))
        self.vector_store.add_documents(chunks)
        return len(chunks)

    def ingest_directory(self, directory: str) -> int:
        total = 0
        for pdf_path in Path(directory).glob("*.pdf"):
            total += self.ingest_file(str(pdf_path))
            logger.info(f"Ingested {pdf_path.name}")
        return total
