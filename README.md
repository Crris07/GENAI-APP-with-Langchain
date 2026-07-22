# RAG with LangChain

This project is a simple Retrieval-Augmented Generation (RAG) example built with LangChain. The main script, [SimpleAppwithLangChain.py](SimpleAppwithLangChain.py), shows how to load a document from the web, split it into smaller chunks, create embeddings, store them in a vector database, and use an LLM to answer questions based on the retrieved context.

## What this project does

The workflow in the script includes:

- Loading content from a web page using LangChain document loaders
- Splitting the text into manageable chunks
- Generating embeddings with OpenAI embeddings
- Storing the embeddings in a FAISS vector store
- Retrieving the most relevant chunks for a user query
- Building a retrieval-based QA chain with an LLM

## Prerequisites

Before running the project, make sure you have:

- Python 3.9 or newer
- pip installed
- API access for OpenAI
- Optional: LangSmith account and API key for tracing

## Installation

1. Clone or open the project folder.
2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your credentials:

   ```env
   OPENAI_API_KEY=your_openai_api_key
   LANGCHAIN_API_KEY=your_langchain_api_key
   LANGCHAIN_PROJECT=your_project_name
   ```

## Running the app

Run the main script:

```bash
python SimpleAppwithLangChain.py
```

## Project files

- [SimpleAppwithLangChain.py](SimpleAppwithLangChain.py) - Main LangChain RAG example
- [requirements.txt](requirements.txt) - Python dependencies for the project

## Notes

- This project is intended as a beginner-friendly example of a LangChain-based RAG pipeline.
- Depending on your installed package versions, you may need to adjust import statements or API usage slightly.
- If you want to enable LangSmith tracing, keep the LangChain environment variables configured as shown above.

