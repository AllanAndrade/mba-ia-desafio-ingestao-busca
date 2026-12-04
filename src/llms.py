
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from typing import Literal

load_dotenv()

# Funções para inicializar diferentes modelos de linguagem
# Observe que as funções são chamadas com get_, indicando que elas retornam um objeto.

ModelName = Literal[
    "gemini-flash",
    "gpt-nano",
    "qwen",
    "deepseek",
]


def get_llm(model_name: ModelName, temperature: float):
    if model_name == "gemini-flash":
        return get_gemini_flash()
    elif model_name == "gpt-nano":
        return get_gpt_nano(temperature)
    elif model_name == "qwen":
        return get_qwen(temperature)
    elif model_name == "deepseek":
        return get_deepseek(temperature)
    else:
        raise ValueError(f"Unknown model name: {model_name}")

def get_gemini_flash():
    return init_chat_model(
        model="gemini-3.6-flash",
        model_provider="google_genai",
    )


def get_gpt_nano(temperature: float):
    return init_chat_model(
        model="gpt-5-nano",
        model_provider="openai",
        temperature=temperature,
    )


def get_qwen(temperature: float):
    return init_chat_model(
        model="qwen3:8b",
        model_provider="ollama",
        base_url="http://localhost:11434",
        reasoning=False,
        temperature=temperature,
    )


def get_deepseek(temperature: float):
    return init_chat_model(
        model="deepseek-r1:8b",
        model_provider="ollama",
        base_url="http://localhost:11434",
        temperature=temperature,
    )
