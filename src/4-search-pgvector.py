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

query = "Tell me more about GPT-6 thinking evaluation and performance results comparing to GPT-5, GPT-4 and GPT-3.5"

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

# Executa a busca
results = store.similarity_search_with_score(query, k=3) # K =  quantidade de resultados a serem retornados

# Exibe os resultados
for i, (doc, score) in enumerate(results, start=1):
    print("="*50)
    print(f"Resultado {i} (score: {score:.2f}):")
    print("="*50)

    print("\nTexto:\n")
    print(doc.page_content.strip())

    print("\nMetadados:\n")
    for k, v in doc.metadata.items():
        print(f"{k}: {v}")