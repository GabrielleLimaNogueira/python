alunos = [
    {"nome": "Fulano", "nota": 8.5},
    {"nome": "Beltrano", "nota": 6.0},
    {"nome": "Siclano", "nota": 9.5},
]

soma = 0
for aluno in alunos:
    print(aluno["nome"], "- nota", aluno["nota"])
    soma = soma + aluno["nota"]

print("Média da turma:", soma / len(alunos))