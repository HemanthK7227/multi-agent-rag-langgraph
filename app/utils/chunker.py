from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(text: str, metadata: dict = None, chunk_size: int = 512, chunk_overlap: int = 64) -> list[dict]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_text(text)
    return [
        {"text": chunk, "metadata": metadata or {}}
        for chunk in chunks if chunk.strip()
    ]
