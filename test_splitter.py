from langchain.document_loaders import TextLoader
from langchain.text_splitters import CharacterTextSplitter

def test_splitter_basic(tmp_path):
    txt = "a " * 300
    path = tmp_path / "t.txt"
    path.write_text(txt)
    loader = TextLoader(str(path))
    docs = loader.load()
    splitter = CharacterTextSplitter(chunk_size=50, chunk_overlap=10)
    chunks = splitter.split_documents(docs)
    assert len(chunks) >= 5
