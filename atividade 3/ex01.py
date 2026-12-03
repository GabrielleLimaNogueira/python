produto = {"nome": "Mouse", "preco": 49.90, "quantidade": 10}

print(produto["nome"])
print(produto["preco"])

produto["quantidade"] = 50
produto["categoria"] = "Periféricos"

for chave in produto:
    print(chave, ":", produto[chave])