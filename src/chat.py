import os
from pathlib import Path
from search import search_prompt
from langchain_core.prompts import PromptTemplate
from llms import get_llm


def main():

    for k in ("GOOGLE_API_KEY", "PGVECTOR_URL","PGVECTOR_COLLECTION", "PDF_PATH", "EMBEDDING_MODEL"):
        if not os.getenv(k):
            raise RuntimeError(f"Environment variable {k} is not set")


    print("Assistente iniciado. Digite 'sair' para encerrar.\n")

    while True:
        pergunta = input("Você: ").strip()

        if pergunta.lower() in ("sair", "exit", "quit"):
            print("Encerrando...")
            break

        if not pergunta:
            continue

        contexto = search_prompt(pergunta)
        prompt_template = Path("src/prompt.txt").read_text(encoding="utf-8")
        template = PromptTemplate(
            input_variables=["contexto", "pergunta"],
            template=prompt_template
        )
        prompt_final = template.format(contexto=contexto, pergunta=pergunta)

        # Inicialização do modelo
        model = get_llm("gemini-flash", 0)

        # Invoke model
        response = model.invoke(prompt_final)

        print(f"\nAssistente: {response.text}" + "\n")
        
    
        if not response:
            print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")
            return


if __name__ == "__main__":
    main()    