# Ingestão e Busca Semântica com LangChain e Postgres

Desafio referente ao módulo Introdução ao LangChain.

- Instituição: Faculdade Full Cycle de Tecnologia
- Curso: MBA em Engenharia de Software com IA
- Turma: MBA em Engenharia de Software com IA (Turma 6)

## Requisitos

- Python 3
- Docker 29

## Ordem de execução

1. Clonar este repositório e acessar a pasta do mesmo:

```bash
git clone git@github.com:AllanAndrade/mba-ia-desafio-ingestao-busca.git
cd mba-ia-desafio-ingestao-busca
```

2. Subir o banco de dados:

```bash
docker compose up -d
```

3. Criar o ambiente virtual:

```bash
python3 -m venv venv
```

4. Ativar ambiente virtual:

```bash
source venv/bin/activate
```

5. Instalar dependências:

```bash
pip install -r requirements.txt
```

6. Criar arquivo para variáveis de ambiente:

Copie o arquivo de exemplo `.env.example` para `.env`

```bash
cp .env.example .env
```

7. Ajustar variáveis de ambiente:

Edite o arquivo `.env` e preencha o valor da variável `GOOGLE_API_KEY` com uma chave válida.

8. Executar ingestão do PDF:

```bash
python3 src/ingest.py
```

9. Rodar o chat:

```bash
python src/chat.py
```
