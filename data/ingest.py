from data.loader import load_document
from data.splitter import split_documents
from data.vector_store import create_vectordb
from dotenv import load_dotenv

load_dotenv()

def ingest(file_path):
    try:
        docs = load_document(file_path)
        chunks = split_documents(docs)
        create_vectordb(chunks)
        return f"Document indexed successfully. Chunks created: {len(chunks)}"
    except Exception as e:
        return f"Error indexing document: {str(e)}"
