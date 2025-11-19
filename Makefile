# Makefile for common tasks
.PHONY: setup ingest demo streamlit test docker-build

setup:
	python3 -m venv .venv
	. .venv/bin/activate && pip install -r requirements.txt

ingest:
	python main.py ingest --speech speech.txt --chroma-dir ./chroma_db

demo:
	python main.py demo

streamlit:
	streamlit run streamlit_app.py

test:
	pytest -q

docker-build:
	docker build -t ambedkargpt:latest .
