# Ingestão e Busca Semântica com LangChain e Postgres

Desafio referente ao módulo Introdução ao LangChain.


- Instituição: Faculdade Full Cycle de Tecnologia
- Curso: MBA em Engenharia de Software com IA
- Turma: MBA em Engenharia de Software com IA (Turma 6)

## Requisitos

- Python 3
- Docker 29

## Instalação

- Subir os serviços no Docker e baixar os modelos: `qwen3:8b` e `nomic-embed-text`: 
```bash
cd docker
docker compose up -d
docker exec -it ollama ollama pull qwen3:8b
docker exec -it ollama ollama pull nomic-embed-text
cd ..
```

- Criar e ativar o ambiente virtual com o python 3 e instalar as dependências do projeto: 

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

- Copie o arquivo `.env.example` para `.env` e preencha em `.env` os valores das chaves.


