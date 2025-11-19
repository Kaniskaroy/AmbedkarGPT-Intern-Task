# Addendum — Extras added

This repo now includes:
- Streamlit UI: `streamlit_app.py` (run `streamlit run streamlit_app.py`)
- Makefile: common tasks (setup, ingest, demo, streamlit, test, docker-build)
- Dockerfile: builds a Python environment + Streamlit (Ollama must be installed on the host)
- GitHub Actions CI: `.github/workflows/ci.yml` to run tests on push/pull requests
- Tests: `tests/` verifying ingestion and splitter behavior
- `expected_outputs.md`: sample Q→A pairs for reviewers

**Note about Ollama**: Ollama runs on the host (recommended) — the Docker image does not install Ollama. In production, deploy Ollama on the same host or use a remote LLM endpoint.
