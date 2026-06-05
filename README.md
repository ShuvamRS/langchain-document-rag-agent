# LangChain Document RAG Agent

This project is a LangChain document RAG app. It lets a user upload a document, index it into a vector database, and ask questions about the document through a chat interface.

The app also shows citations from the retrieved document chunks.

## Features

- Upload and ingest a PDF or DOCX document
- Split document text into chunks
- Create embeddings with OpenAI
- Store chunks in Chroma
- Search the indexed document with a LangChain tool
- Answer document questions through an agent
- Show citations with source, page, and chunk information
- Gradio user interface
- Session memory

## Tech Stack

- Python
- LangChain
- OpenAI
- Chroma
- Gradio

## Project Structure

```text
.
├── agent/              # Agent, tools, and memory
├── app/                # Gradio app
├── config/             # App settings
├── data/               # Loading, splitting, embeddings, vector DB, ingestion
├── sample_data/        # Sample PDF for testing
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup

Clone the repository:

```bash
git clone https://github.com/ShuvamRS/langchain-document-rag-agent.git
cd langchain-document-rag-agent
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```bash
cp .env.example .env
```

Add your OpenAI API key:

```text
OPENAI_API_KEY=your_openai_api_key_here
```

## Run the App

Start the Gradio app:

```bash
python -m app.ui
```

Then open the local Gradio URL shown in the terminal.

## How to Use

1. Open the app.
2. Upload a PDF or DOCX document.
3. Click **Ingest Document**.
4. Ask questions about the uploaded document.
5. Check the citations section for source and page references.

A sample PDF is included in:

```text
sample_data/nke-10k-2023.pdf
```

You can use it to quickly test the app.

## Main Files

```text
app/ui.py                  # Gradio interface
agent/core.py              # Builds the LangChain agent
agent/tools.py             # Document search tool
agent/memory.py            # Session memory
data/ingest.py             # Document ingestion pipeline
data/loader.py             # PDF/DOCX loading
data/splitter.py           # Text splitting
data/embedding.py          # Embedding model
data/vector_store.py       # Chroma vector database
config/settings.py         # App settings
```

## Notes

The local Chroma database is created at runtime in `vector_db/`.
