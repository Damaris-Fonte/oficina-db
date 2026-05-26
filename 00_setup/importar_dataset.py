import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

import requests
from utils.conexao import get_colecao
from utils.ia import gerar_embedding

colecao = get_colecao()

def baixar_produtos():
    """Busca todos os 194 produtos do DummyJSON."""
    print(" Baixando produtos do DummyJSON...")
    url = "https://dummyjson.com/products?limit=194"
    resposta = requests.get(url)
    dados = resposta.json()
    return dados["products"]

def adaptar_para_mongodb(produto: dict) -> dict:
    """Transforma o produto para o formato da oficina."""
    return {
        "nome": produto["title"],
        "descricao_curta": produto["description"],
        "categoria": produto["category"],
        "preco": produto["price"],
        "desconto_percentual": produto["discountPercentage"],
        "avaliacao_media": produto["rating"],
        "estoque": produto["stock"],
        "marca": produto.get("brand", "Sem marca"),
        "tags": produto.get("tags", []),
        "imagens": produto["images"],
        "thumbnail": produto["thumbnail"],
        "atributos": {
            "peso": produto.get("weight"),
            "dimensoes": produto.get("dimensions"),
            "garantia": produto.get("warrantyInformation"),
            "envio": produto.get("shippingInformation"),
            "disponibilidade": produto.get("availabilityStatus"),
        }
    }

def importar():
    produtos_raw = baixar_produtos()
    print(f" {len(produtos_raw)} produtos encontrados\n")

    inseridos = 0
    for p in produtos_raw:
        doc = adaptar_para_mongodb(p)

        # Gera embedding do nome + descrição + categoria
        texto_emb = f"{doc['nome']} {doc['descricao_curta']} {doc['categoria']} {' '.join(doc['tags'])}"
        doc["embedding"] = gerar_embedding(texto_emb)

        colecao.insert_one(doc)
        inseridos += 1
        print(f" [{inseridos}/{len(produtos_raw)}] {doc['nome']}")

    print(f"\n Importação concluída! {inseridos} produtos no MongoDB.")

if __name__ == "__main__":
    importar()