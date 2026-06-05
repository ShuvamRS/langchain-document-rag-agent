from langchain.tools import tool
from data.vector_store import load_vectordb
from langchain_community.document_loaders import PyPDFLoader

@tool
def document_search(query: str, k: int = 4):
    """
    Search the vector database for relevant documents based on the query.

    Args:
        query (str): The search query.
        k (int): The number of top documents to retrieve. Default is 4.
    """
    vectordb = load_vectordb()
    docs = vectordb.similarity_search(query, k=k)

    results = []
    for doc in docs:
        source = doc.metadata.get('source', 'unknown')
        page = doc.metadata.get('page', 'unknown')
        chunk_id = doc.metadata.get('chunk_id', 'unknown')
        results.append(f"Source: {source}, Page: {page}, Chunk ID: {chunk_id}\nContent: {doc.page_content}\n")

    return "\n\n---\n\n".join(results)

@tool
def summarize_document(file_path: str) -> str:
    """
    Load a PDF document from the given file path and return its page text.
    """
    docs = PyPDFLoader(file_path).load()

    blocks = []
    for d in docs:
        blocks.append(f"PAGE {d.metadata.get('page')}:\n{d.page_content}")

    return "\n\n".join(blocks)
