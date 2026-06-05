from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader

def load_document(file_path):
    if file_path.endswith('.pdf'):
        loader = PyPDFLoader(file_path)
    elif file_path.endswith('.docx'):
        loader = Docx2txtLoader(file_path)
    else:
        raise ValueError("Unsupported file format")
    
    docs = loader.load()

    for i, d in enumerate(docs):
        d.metadata['source'] = f"{file_path}"
        d.metadata['page'] = i + 1

    return docs