import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

import json
from utils.ia import gerar_texto, gerar_embedding
from utils.conexao import get_colecao

colecao = get_colecao()

def estruturar_produto(texto_bruto: str) -> dict:
    prompt = f"""
    Você é um especialista em catálogos de e-commerce.
    Analise a descrição abaixo e retorne APENAS um JSON com os campos:
    - nome (string)
    - categoria (string)
    - descricao_curta (string, max 100 chars)
    - preco (float)
    - atributos (objeto com campos variáveis conforme o produto)
    - tags (array de strings para busca)
    - avaliacao_media (float, se mencionado)

    Retorne somente o JSON puro, sem markdown.

    Descrição:
    {texto_bruto}
    """
    texto = gerar_texto(prompt).strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(texto)

def inserir_produto(texto_bruto: str):
    print("Estruturando com Gemini...")
    doc = estruturar_produto(texto_bruto)

    print("Gerando embedding...")
    texto_para_embedding = f"{doc['nome']} {doc['descricao_curta']} {' '.join(doc['tags'])}"
    doc["embedding"] = gerar_embedding(texto_para_embedding)

    resultado = colecao.insert_one(doc)
    doc.pop("embedding")
    print(f"Produto inserido! ID: {resultado.inserted_id}")
    print(json.dumps(doc, indent=2, ensure_ascii=False))
    return doc

if __name__ == "__main__":
    texto = """
    Fone de ouvido Bluetooth JBL Tune 510BT, driver de 40mm,
    bateria de 40 horas, dobrável, compatível com Alexa e Google Assistente,
    disponível nas cores preto, branco e azul. Preço: R$ 249,00.
    """
    inserir_produto(texto)