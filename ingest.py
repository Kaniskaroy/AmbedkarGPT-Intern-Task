"""
ingest.py - ingestion pipeline
Creates embeddings and persists to Chroma DB.
"""
import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

def ingest(speech_path: str, chroma_dir: str, chunk_size: int = 1000, chunk_overlap: int = 200):
    os.makedirs(chroma_dir, exist_ok=True)
    print(f"[ingest] Loading speech from: {speech_path}")
    loader = TextLoader(speech_path, encoding="utf-8")
    docs = loader.load()
    print(f"[ingest] Loaded {len(docs)} documents (raw). Splitting into chunks...")
    splitter = CharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    chunks = splitter.split_documents(docs)
    print(f"[ingest] Created {len(chunks)} chunks. Building embeddings (this may take a moment)...")
    embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    # Attach simple metadata: chunk id
    for i, c in enumerate(chunks):
        if c.metadata is None:
            c.metadata = {}
        c.metadata["chunk_id"] = f"chunk_{i}"
    chroma = Chroma.from_documents(documents=chunks, embedding=embedding, persist_directory=chroma_dir, collection_name="ambedkar_speech")
    chroma.persist()
    print(f"[ingest] Persisted {len(chunks)} chunks to Chroma at {chroma_dir}")