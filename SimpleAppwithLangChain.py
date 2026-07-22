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

query = "Langsmith has two usage limits: totsl traces and extended"
result = vectorstoredb.similarity_search(query)
result[0].page_content

## Retrieval Chain, Document chain

from langchain_openai import ChatOpenAI
llm = ChatOpenAI(Model = "gpt-4o'")

from langchains.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts

prompt = ChatPromptTemplate.from_template

"""
Answer the following questions based only on the provided context:
<context>
{context}
</context>

"""

document_chain = create_stuff_documents_chain(llm,prompt)
document_chain
from langchain_core.document import Document
document_chain.invoke({
    "input": "LangSmith has two usage limits: total traces and extended"
    "context" : [Document(page_content="LangSmith has two usage limits: total traces and extended")]
})

## Retrieval 
retrieval = vectorstoredb.as_retrieval
from langchain.chains import create_retrieval_chain
retrival_chain = create_retrieval_chain(retrieval, document_chain)

retrival_chain

## Get the respnse from the LLM

response = retrieval_chain.invoke({"input": "LangSmith has two usage limits: total traces and extended"})
response["answer"]
response