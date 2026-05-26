import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from utils.conexao import get_colecao
from utils.ia import gerar_embedding

colecao = get_colecao()

def buscar_produtos(pergunta: str, limite: int = 3) -> list:
    vetor = gerar_embedding(pergunta)

    pipeline = [
        {
            "$vectorSearch": {
                "index": "produtos",
                "path": "embedding",
                "queryVector": vetor,
                "numCandidates": 20,
                "limit": limite
            }
        },
        {
            "$project": {
                "nome": 1, "categoria": 1,
                "descricao_curta": 1, "preco": 1, "tags": 1,
                "score": {"$meta": "vectorSearchScore"},
                "_id": 0
            }
        }
    ]
    return list(colecao.aggregate(pipeline))

if __name__ == "__main__":
    pergunta = "wireless earbuds long battery"
    print(f"Buscando: '{pergunta}'\n")
    resultados = buscar_produtos(pergunta)

    for r in resultados:
        print(f"{r['nome']} | R$ {r.get('preco','?')} | Score: {r['score']:.4f}")
        print(f"{r['descricao_curta']}\n")