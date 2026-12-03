contatos = [
    {"nome": "Fulano", "telefone": "61 9999-9999"},
    {"nome": "Beltrano", "telefone": "61 8888-8888"},
    {"nome": "Siclano", "telefone": "61 7777-7777"},
]

# Cadastrar: adicionar um novo dicionário na lista
novo = {"nome": "Mikoto", "telefone": "61 6666-6666"}
contatos.append(novo)


# Listar: percorrer a lista e mostrar os contatos
#for contatos in contatos:
#  print(contatos["nome"], "-", contatos["telefone"])


# Listar numerado, para o usuário escolher qual excluir
for i in range(len(contatos)):
    print(i + 1, "-", contatos[i]["nome"])

numero = int(input("Número do contato a excluir: "))
removido = contatos.pop(numero - 1)
print("Contato removido:", removido["nome"])



























