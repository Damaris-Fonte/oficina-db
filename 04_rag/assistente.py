import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '03_buscas'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from utils.ia import gerar_texto
from busca_semantica import buscar_produtos

def assistente_ecommerce(pergunta: str) -> str:
    produtos = buscar_produtos(pergunta)

    if not produtos:
        return "No products found for this search."

    contexto = "\n".join([
        f"- {p['nome']} (R$ {p.get('preco','?')}): {p['descricao_curta']}"
        for p in produtos
    ])

    prompt = f"""You are a helpful e-commerce assistant.
Based only on the products listed below from the catalog, answer the customer's question.
Be direct and mention prices when available.

Available products:
{contexto}

Customer question: {pergunta}"""

    return gerar_texto(prompt)

if __name__ == "__main__":
    perguntas = [
        "Which product is best for remote work?",
        "Is there anything for the gym?",
        "What is the cheapest product available?"
    ]
    for p in perguntas:
        print(f"{p}")
        print(f"{assistente_ecommerce(p)}\n")
        print("-" * 50)