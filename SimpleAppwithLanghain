import os 
from dotenv import load_dotenv
load_dotenv

os.environ["GROQ_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT")

##Data Ingestion

from langchain_community.document_loaders import WebBaseLoader
loader = WebBaseLoader("https://docs.smith.langchain.com/tutorials/Administrators/manage_spend")
loader
docs = loader.load()
docs

## Chunking
from langchain_text_splitters import RecursiveCharacterTextSplitter
text_splitter = RecursiveCharacterTextSplitter(chunk_size =600. chunk_overlap=150)
docs = text_splitter(docs)
docs

## Vector converter
from langchain_openai import OpenAIEmbeddings
embedding = OpenAIEmbeddings()

## Store vectors with FAISS 
from langchain_community.vectorstores import FAISS
vectorstoredb = FAISS.from_documents(docs, embedding)

## Query Retrieval



