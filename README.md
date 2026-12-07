# Ingestão e Busca Semântica com LangChain e Postgres

Desafio referente ao módulo Introdução ao LangChain.


- Instituição: Faculdade Full Cycle de Tecnologia
- Curso: MBA em Engenharia de Software com IA
- Turma: MBA em Engenharia de Software com IA (Turma 6)

## Requisitos

- Python 3
- Docker 29

## Instalação

- Subir os serviços no Docker: 
```bash
docker compose up -d
```

- Criar e ativar o ambiente virtual com o python 3 e instalar as dependências do projeto: 

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

- Copie o arquivo `.env.example` para `.env` e preencha em `.env` os valores das chaves.

## Execução

A execução só deve ser realizada após a instalação concluída.

### Ingestão

Para fazer a ingestão do arquivo PDF que consta na variável de ambiente `PDF_PATH`, execute:

```bash
python3 src/ingest.py
```
Observação: A ingestão de um arquivo só deve ser realizada uma vez.

### Chat para perguntas

Para realizar perguntas para o modelo LLM, usando o RAG como contexto, execute:

```bash
python3 src/chat.py
```