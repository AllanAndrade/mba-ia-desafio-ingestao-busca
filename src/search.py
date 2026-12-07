import os
from pathlib import Path
from dotenv import load_dotenv

from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_postgres import PGVector
from langchain_core.prompts import PromptTemplate

# from langchain_openai import OpenAIEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

def search_prompt(question=None):
  for k in ("GOOGLE_API_KEY", "PGVECTOR_URL","PGVECTOR_COLLECTION", "EMBEDDING_MODEL"):
      if not os.getenv(k):
          raise RuntimeError(f"Environment variable {k} is not set")


  # Define o modelo a ser usado para gerar embeddings. 
  embeddings = GoogleGenerativeAIEmbeddings(
    model=os.getenv("EMBEDDING_MODEL"),
    output_dimensionality=128,  # Opcional: 128 a 3072 (ex.: 768, 1536 ou 3072)
  )

  # Gerar embeddings para os documentos enriquecidos
  store = PGVector(
      embeddings=embeddings,
      collection_name=os.getenv("PGVECTOR_COLLECTION"),
      connection=os.getenv("PGVECTOR_URL"),
      use_jsonb=True, # JSON BINÁRIO
  )

  # Executa a busca de similaridade no banco de dados usando o texto gerado pelo prompt
  results = store.similarity_search_with_score(question, k=10) # K =  quantidade de resultados a serem retornados

  # Exibe os resultados
  resultado = ''
  for i, (doc, score) in enumerate(results, start=1):
      resultado += doc.page_content.strip() + "\n"
  return resultado
