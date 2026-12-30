The .venv folder is automatically created.

The __init__.py file can remain empty. It helps make app a Python package.

uvicorn app.main:app --reload
| Command | Meaning |
|--------|--------|
| `uvicorn` | ASGI web server |
| `app.main` | Python module location |
| `:app` | FastAPI application object |
| `--reload` | Automatically restart when code changes |


pip freeze > requirements.txt

This saves the installed dependencies and their versions.
Later, another developer can install them using:
pip install -r requirements.txt




# Enterprise RAG Document Intelligence Platform

An end-to-end Retrieval-Augmented Generation (RAG) platform for intelligent document processing and question answering.

## Project Status

🚧 Under Development

## Project Objective

Build an enterprise-style AI platform that allows users to upload PDF and DOCX documents, retrieve relevant information, and generate grounded answers with source citations.

## Technology Stack

- Python
- FastAPI
- Hugging Face Sentence Transformers
- Qdrant
- Gemini / OpenAI
- LangChain
- Streamlit
- RAGAS
- Docker
- Microsoft Azure

## Planned Features

- PDF and DOCX document ingestion
- OCR for scanned documents
- Text preprocessing and chunking
- Vector embedding generation
- Qdrant vector database integration
- Semantic and hybrid search
- Cross-encoder reranking
- LLM-based answer generation
- Source citations
- Conversational history
- RAG evaluation
- FastAPI backend
- Streamlit frontend
- Docker and Azure deployment

## Development Roadmap

- [ ] Part 1: Environment setup
- [ ] Part 2: LLM and RAG fundamentals
- [ ] Part 3: Document extraction
- [ ] Part 4: OCR and preprocessing
- [ ] Part 5: Text chunking
- [ ] Part 6: Embeddings
- [ ] Part 7: Qdrant integration
- [ ] Part 8: RAG pipeline
- [ ] Part 9: Advanced RAG
- [ ] Part 10: Evaluation and testing
- [ ] Part 11: FastAPI and Streamlit
- [ ] Part 12: Deployment

## Author

Purvi Jaiswal
