# Capturar texto
nome = input('Digite seu nome: ')
print(f'Olá, {nome}')

# SEM conversão gera erro (errado para calculo)
# idade = input('Idade: ')
# print(idade + 1) TypeError!

# COM conversão (correto):
idade = int(input('Digite sua idade: '))
print(f'Você tem {idade} anos')
print(f'Em 10 anos você terá {idade + 10} anos')

# float
altura = float(input('Digite sua altura em metros: '))
print(f'Sua altura: {altura:.2f}m')


# Constantes 
PI = 3.14159
TAXA_IPI = 0.10
NOTA_MINIMA = 7.0
NOME_EMPRESA = 'SENAI'

print(f'Empresa: {NOME_EMPRESA}')
print(f'Nota mínima para aprovação: {NOTA_MINIMA}')
