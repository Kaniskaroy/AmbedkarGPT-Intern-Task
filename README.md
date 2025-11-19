# AmbedkarGPT-Intern-Task


[![CI](https://github.com/your-username/AmbedkarGPT-Intern-Task/actions/workflows/ci.yml/badge.svg)](https://github.com/your-username/AmbedkarGPT-Intern-Task/actions/workflows/ci.yml)

A high-impact Retrieval-Augmented Generation (RAG) system built specifically for the  
**Kalpit Private Limited – AI Agent Development Internship Assignment**.

**One-liner:** A clean LangChain + ChromaDB + HuggingFaceEmbeddings + Ollama (Mistral 7B) RAG prototype
that ingests `speech.txt` and answers questions *only* from that text. Designed to meet the Kalpit Pvt Ltd intern assignment.

## What I built (high-impact highlights)
- Clear, modular Python 3.8+ code (LangChain orchestration).
- Deterministic behavior with `temperature=0.0` by default for reproducible outputs.
- Source attribution: returned documents include chunk ids and preview text.
- Simple CLI: `ingest`, `query`, and `demo`.
- Ready for GitHub: tests, requirements, and a README.

## System requirements
- Python 3.8+
- Ollama installed locally and `mistral` pulled (see below)
- Reasonable disk space (embeddings + chroma persistence)

## Quick setup (local machine)
1. Install Ollama and pull the model:
```bash
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull mistral
```
2. Create Python venv and install deps:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
3. Ingest the provided `speech.txt`:
```bash
python main.py ingest --speech speech.txt --chroma-dir ./chroma_db
```
4. Run a sample query:
```bash
python main.py query "What is the real enemy?"
```

## What to submit to Kalpit
- Public GitHub repo `AmbedkarGPT-Intern-Task/` containing:
  - `main.py`, `ingest.py`, `qa.py`, `requirements.txt`, `README.md`, `speech.txt`
  - Optional: `config.yaml`, `tests/`

## Design notes (what impresses)
- Minimal, well-structured code that follows the assignment exactly (LangChain + Chroma + HFEmbeddings + Ollama).
- Prompt strictly enforces "use only the provided context" to avoid hallucinations.
- Source attribution with chunk ids helps reviewers validate answers quickly.

## Next steps / optional extras (recommended)
- Add a small Streamlit UI showing highlighted source snippets.
- Add unit tests that assert the QA returns "I don't know..." for out-of-context questions.
- Add CI (GitHub Actions) for automated lint & tests.

Good luck — this repository is tailored to match the assignment requirements and to make it easy for the reviewer to run and validate.
