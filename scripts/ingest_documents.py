"""CLI: Ingest all PDFs from a directory into the FAISS vector store."""
import argparse, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.services.document_loader import DocumentLoader
from app.core.logging import setup_logging

setup_logging()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Directory with PDF files")
    args = parser.parse_args()
    loader = DocumentLoader()
    total = loader.ingest_directory(args.input)
    print(f"Total chunks indexed: {total}")

if __name__ == "__main__":
    main()
