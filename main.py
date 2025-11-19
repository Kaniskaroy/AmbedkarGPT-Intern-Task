#!/usr/bin/env python3
"""
main.py - CLI entrypoint for AmbedkarGPT-Intern-Task
Usage:
  python main.py ingest --speech speech.txt --chroma-dir ./chroma_db
  python main.py query "What is the real enemy?"
  python main.py demo
"""
import argparse
from ingest import ingest
from qa import query

def build_parser():
    p = argparse.ArgumentParser(description="AmbedkarGPT - simple RAG prototype (LangChain + Chroma + Ollama)")
    sub = p.add_subparsers(dest="cmd", required=True)

    ingest_p = sub.add_parser("ingest", help="Ingest speech.txt into Chroma")
    ingest_p.add_argument("--speech", default="speech.txt")
    ingest_p.add_argument("--chroma-dir", default="./chroma_db")
    ingest_p.add_argument("--chunk-size", type=int, default=1000)
    ingest_p.add_argument("--chunk-overlap", type=int, default=200)

    query_p = sub.add_parser("query", help="Run a single-shot query against the persisted index")
    query_p.add_argument("question", nargs="?", help="Question to ask", default=None)
    query_p.add_argument("--chroma-dir", default="./chroma_db")
    query_p.add_argument("--k", type=int, default=3)
    query_p.add_argument("--temperature", type=float, default=0.0)

    demo_p = sub.add_parser("demo", help="Interactive demo")
    demo_p.add_argument("--chroma-dir", default="./chroma_db")
    demo_p.add_argument("--k", type=int, default=3)

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.cmd == "ingest":
        ingest(args.speech, args.chroma_dir, chunk_size=args.chunk_size, chunk_overlap=args.chunk_overlap)
    elif args.cmd == "query":
        if not args.question:
            print("Please provide a question as an argument, e.g. python main.py query \"What is X?\"")
            return
        answer, sources = query(args.question, chroma_dir=args.chroma_dir, k=args.k, temperature=args.temperature)
        print("\n=== ANSWER ===\n")
        print(answer)
        print("\n=== SOURCES ===\n")
        for i, doc in enumerate(sources):
            preview = doc.page_content[:300].strip().replace("\n", " ")
            print(f"[{i}] (score: {doc.metadata.get('score','-')}) chunk_id:{doc.metadata.get('chunk_id')} -- {preview}\n")
    elif args.cmd == "demo":
        print("Interactive demo — type 'exit' to quit.\n")
        while True:
            q = input("Question: ").strip()
            if q.lower() in ("exit","quit"):
                break
            answer, sources = query(q, chroma_dir=args.chroma_dir, k=args.k)
            print("\n-- Answer --\n")
            print(answer)
            print("\n-- Top source preview --\n")
            if sources:
                print(sources[0].page_content[:600].replace("\n"," "))
            print("\n")

if __name__ == "__main__":
    main()