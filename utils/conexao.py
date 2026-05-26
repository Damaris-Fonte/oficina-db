from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

def get_colecao(nome_colecao: str = "produtos"):
    cliente = MongoClient(os.getenv("MONGO_URI"))
    db = cliente["oficina_ecommerce"]
    return db[nome_colecao]