# Função com um parâmetro
def exibir_cabecalho(titulo):
    print('=' * 30)
    print(titulo)
    print('=' * 30)

exibir_cabecalho('Cadastro de Alunos')
exibir_cabecalho('Relatório de Notas')

# Vários parâmetros
def apresentar_aluno(nome, curso, idade):
    print(nome, 'tem', idade, 'anos e estuda', curso)

apresentar_aluno('Fulano', 'DS', '16')
apresentar_aluno('Beltrano', 'DG', '17')

# Valor padrão
def calcular_desconto(valor, percentual=10):
    desconto = valor * percentual / 100
    print('Desconto:', desconto)

calcular_desconto(200)       # usa 10%
calcular_desconto(200, 25)   # usa 25%