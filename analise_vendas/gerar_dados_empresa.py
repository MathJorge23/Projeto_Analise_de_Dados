import pandas as pd
import random
from datetime import datetime, timedelta

# Listas fictícias
clientes = [
    "Ana Silva", "Bruno Costa", "Carlos Souza", "Daniela Lima",
    "Eduardo Santos", "Fernanda Rocha", "Gabriel Alves",
    "Helena Martins", "Igor Ribeiro", "Juliana Gomes"
]

produtos = [
    "Notebook", "Mouse", "Teclado", "Monitor",
    "Headset", "Cadeira Gamer", "Webcam", "HD Externo"
]

categorias = {
    "Notebook": "Informática",
    "Mouse": "Periféricos",
    "Teclado": "Periféricos",
    "Monitor": "Informática",
    "Headset": "Áudio",
    "Cadeira Gamer": "Móveis",
    "Webcam": "Periféricos",
    "HD Externo": "Armazenamento"
}

cidades = [
    "São Paulo", "Rio de Janeiro", "Belo Horizonte",
    "Curitiba", "Porto Alegre", "Salvador"
]

formas_pagamento = [
    "Cartão de Crédito",
    "Boleto",
    "Pix",
    "Cartão de Débito"
]

dados = []

data_inicio = datetime(2023, 1, 1)

for i in range(500):

    produto = random.choice(produtos)
    quantidade = random.randint(1, 5)
    preco = round(random.uniform(50, 5000), 2)

    registro = {
        "id_venda": i + 1,
        "data": data_inicio + timedelta(days=random.randint(0, 730)),
        "cliente": random.choice(clientes),
        "cidade": random.choice(cidades),
        "produto": produto,
        "categoria": categorias[produto],
        "quantidade": quantidade,
        "preco_unitario": preco,
        "valor_total": round(quantidade * preco, 2),
        "forma_pagamento": random.choice(formas_pagamento)
    }

    dados.append(registro)

df = pd.DataFrame(dados)

df.to_csv("vendas_empresa.csv", index=False, encoding="utf-8")

print("Arquivo vendas_empresa.csv criado com sucesso!")