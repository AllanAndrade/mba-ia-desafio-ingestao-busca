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
for k in ("OPENAI_API_KEY", "PGVECTOR_URL","PGVECTOR_COLLECTION"):
    if not os.getenv(k):
        raise RuntimeError(f"Environment variable {k} is not set")


############################################################################
### READ PDF
############################################################################

pdf_path = Path("data/doc-52-2022.pdf")

reader = PdfReader(pdf_path)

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



############################################################################
### ENRICHED
############################################################################

# enriched = []
# for d in splits:
#     meta = {k: v for k, v in d.metadata.items() if v not in ("", None)}
#     new_doc = Document(
#         page_content=d.page_content,
#         metadata=meta
#     )
#     enriched.append(new_doc)

# Versão do Python mais moderna, usando list comprehension
enriched = [
    Document(
        page_content=d.page_content,
        metadata={k: v for k, v in d.metadata.items() if v not in ("", None)}
    )
    for d in splits
]    

# ID generation for each document
ids = [f"doc-{i}" for i in range(len(enriched))]

# Define o modelo a ser usado para gerar embeddings. Pode ser o modelo da OpenAI ou o modelo Ollama, dependendo da sua escolha.
# embeddings = OpenAIEmbeddings(model=os.getenv("OPENAI_MODEL","text-embedding-3-small"))
embeddings = OllamaEmbeddings(model="nomic-embed-text", base_url="http://localhost:11434")

# Gerar embeddings para os documentos enriquecidos
store = PGVector(
    embeddings=embeddings,
    collection_name=os.getenv("PGVECTOR_COLLECTION"),
    connection=os.getenv("PGVECTOR_URL"),
    use_jsonb=True, # JSON BINÁRIO
)

# Adicionar os documentos enriquecidos ao banco de dados PostgreSQL usando PGVector
store.add_documents(documents=enriched, ids=ids)