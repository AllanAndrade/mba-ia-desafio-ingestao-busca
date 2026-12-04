import os
from pathlib import Path
from dotenv import load_dotenv

from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_postgres import PGVector

# from langchain_openai import OpenAIEmbeddings
from langchain_ollama import OllamaEmbeddings


load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")

def ingest_pdf():
    for k in ("OPENAI_API_KEY", "PGVECTOR_URL","PGVECTOR_COLLECTION"):
        if not os.getenv(k):
            raise RuntimeError(f"Environment variable {k} is not set")


    ############################################################################
    ### READ PDF
    ############################################################################

    reader = PdfReader(PDF_PATH)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        content = page.extract_text() or ""

        document = Document(
            page_content=content,
            metadata={
                "source": str(pdf_path),
                "page": page_number,
                "total_pages": len(reader.pages)
            }
        )

        documents.append(document)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    splits = text_splitter.split_documents(documents)


    # Enrichment using list comprehension
    enriched = [
        Document(
            page_content=d.page_content,
            metadata={k: v for k, v in d.metadata.items() if v not in ("", None)}
        )
        for d in splits
    ]    

    # ID generation for each document
    ids = [f"doc-{i}" for i in range(len(enriched))]

    # Defines the embedding model
    embeddings = OllamaEmbeddings(model="nomic-embed-text", base_url="http://localhost:11434")

    # Generates embeddings for enriched documents
    store = PGVector(
        embeddings=embeddings,
        collection_name=os.getenv("PGVECTOR_COLLECTION"),
        connection=os.getenv("PGVECTOR_URL"),
        use_jsonb=True, # Binary JSON 
    )

    # Add to PostgreSQL using PGVector
    store.add_documents(documents=enriched, ids=ids)    


if __name__ == "__main__":
    ingest_pdf()