import ollama
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

MODELO = "qwen2.5:1.5b"

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

def gerar_texto(prompt: str) -> str:
    resposta = ollama.chat(
        model=MODELO,
        messages=[{"role": "user", "content": prompt}]
    )
    return resposta.message.content

def gerar_embedding(texto: str) -> list:
    return embedding_model.encode(texto).tolist()