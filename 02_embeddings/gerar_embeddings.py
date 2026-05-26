import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from utils.conexao import get_colecao
from utils.ia import gerar_embedding

colecao = get_colecao()

def atualizar_embeddings():
    sem_embedding = colecao.find({"embedding": {"$exists": False}})
    atualizados = 0

    for doc in sem_embedding:
        texto = f"{doc.get('nome','')} {doc.get('descricao_curta','')} {' '.join(doc.get('tags',[]))}"
        emb = gerar_embedding(texto)
        colecao.update_one({"_id": doc["_id"]}, {"$set": {"embedding": emb}})
        atualizados += 1
        print(f" Atualizado: {doc.get('nome')}")

    print(f"\n {atualizados} documentos atualizados.")

if __name__ == "__main__":
    atualizar_embeddings()