# RAG Chatbot Integration Steps

## Overview
The RAG (Retrieval-Augmented Generation) system will allow users to ask questions and get answers based *only* on the textbook content.

## Architecture
1.  **Ingestion Pipeline**: Python script to read Markdown files, split them into chunks, generate embeddings, and store them in Qdrant.
2.  **Vector Database**: Qdrant (Cloud or Local).
3.  **Backend API**: FastAPI service to handle queries, search Qdrant, and prompt the LLM.
4.  **Frontend**: React component in Docusaurus to call the API.

## Step 1: Setup Qdrant
*   **Cloud**: Sign up at [cloud.qdrant.io](https://cloud.qdrant.io/). Get URL and API Key.
*   **Local**: `docker run -p 6333:6333 qdrant/qdrant`

## Step 2: Ingestion Script (`ingest.py`)
```python
import os
from langchain.document_loaders import DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Qdrant

# Load Docs
loader = DirectoryLoader('../docs', glob="**/*.md", loader_cls=TextLoader)
documents = loader.load()

# Split Docs
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
texts = text_splitter.split_documents(documents)

# Embed & Store
embeddings = OpenAIEmbeddings()
qdrant = Qdrant.from_documents(
    texts,
    embeddings,
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY"),
    collection_name="textbook"
)
print("Ingestion Complete!")
```

## Step 3: Backend API (`main.py`)
```python
from fastapi import FastAPI
from pydantic import BaseModel
from langchain.vectorstores import Qdrant
from langchain.embeddings import OpenAIEmbeddings
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI
import os

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/ask")
async def ask(query: Query):
    embeddings = OpenAIEmbeddings()
    client = Qdrant(
        client=..., 
        collection_name="textbook", 
        embeddings=embeddings
    )
    qa = RetrievalQA.from_chain_type(
        llm=OpenAI(),
        chain_type="stuff",
        retriever=client.as_retriever()
    )
    return {"answer": qa.run(query.question)}
```

## Step 4: Frontend Integration
Create a `ChatWidget.tsx` component in `src/components/` and add it to `src/theme/Layout` or a specific page.
