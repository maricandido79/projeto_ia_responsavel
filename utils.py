import json
import os

ARQUIVO = "clientes.json"

def carregar_clientes():
    if not os.path.exists(ARQUIVO):
        return {}

    if os.path.getsize(ARQUIVO) == 0:
        return {}

    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_clientes(clientes):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(clientes, f, indent=4, ensure_ascii=False)
