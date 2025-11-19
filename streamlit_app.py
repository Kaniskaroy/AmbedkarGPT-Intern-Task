"""
streamlit_app.py - Simple Streamlit UI for AmbedkarGPT
Run: streamlit run streamlit_app.py
The app will load the Chroma DB (if present) and allow interactive Q&A.
Note: Ollama must be installed locally for the LLM responses to work.
"""
import streamlit as st
from qa import query
import os

st.set_page_config(page_title="AmbedkarGPT Demo", layout="centered")
st.title("AmbedkarGPT — RAG demo")
st.markdown("Ask questions about the ingested speech. Answers are generated using only the provided context.")

chroma_dir = st.sidebar.text_input("Chroma directory", "./chroma_db")
k = st.sidebar.slider("Retriever k", 1, 10, 3)
temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.0, step=0.05)

if not os.path.exists(chroma_dir):
    st.warning("Chroma DB not found. Run `python main.py ingest` first.")
else:
    q = st.text_input("Question", "")
    if st.button("Ask") and q.strip():
        with st.spinner("Querying..."):
            try:
                answer, sources = query(q, chroma_dir=chroma_dir, k=k, temperature=temperature)
                st.subheader("Answer")
                st.write(answer)
                st.subheader("Top sources")
                for i, src in enumerate(sources):
                    st.markdown(f"**Source [{i}] chunk_id:** `{src.metadata.get('chunk_id')}`")
                    st.write(src.page_content[:800])
            except Exception as e:
                st.error(f"Error: {e}")
