"""
qa.py - retrieval + LLM wrapper
Implements a RetrievalQA chain using LangChain's Ollama + Chroma retriever.
"""
from typing import List, Tuple
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

# Prompt that forces model to only use provided context
PROMPT = PromptTemplate(
    input_variables=["context","question"],
    template=(
        "You are given the following CONTEXT extracted from a short speech. "
        "Answer the QUESTION using ONLY the CONTEXT. If the answer is not present in the context, say "
        "\"I don't know based on the provided text.\" Do NOT use outside knowledge.\n\n"
        "CONTEXT:\n{context}\n\nQUESTION: {question}\n\nAnswer:"
    )
)

def build_chain(chroma_dir: str, k: int = 3, temperature: float = 0.0):
    embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    chroma = Chroma(persist_directory=chroma_dir, collection_name="ambedkar_speech", embedding_function=embedding)
    retriever = chroma.as_retriever(search_kwargs={"k": k})
    # Ollama LLM wrapper (assumes ollama & Mistral are installed locally)
    llm = Ollama(model="mistral", temperature=temperature)
    qa = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever,
        return_source_documents=True,
                                     chain_type_kwargs={"prompt": PROMPT})
    return qa

def query(question: str, chroma_dir: str = "./chroma_db", k: int = 3, temperature: float = 0.0) -> Tuple[str, List]:
    qa = build_chain(chroma_dir=chroma_dir, k=k, temperature=temperature)
    res = qa({"query": question})
    answer = res.get("result") or res.get("answer") or ""
    sources = res.get("source_documents") or []
    return answer, sources