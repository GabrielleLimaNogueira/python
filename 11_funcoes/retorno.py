# Função sem retorno
"""def somar(a, b):
    print(a + b)

resultado = somar(3,4)
print('Resultado: ', resultado)
print('O dobro é: ', resultado * 2)
print('Somando direto: ', somar(10, 5))"""





# Retorno com decisão
def verificar_situacao(media):
    """Retorna a situação de acordo com a média.
    
    Parâmetros:
    média: média final do aluno, de 0 a 10.
    
    Retorna:
    Aprovado para média maior ou igual a 7.
    Recuperação para média maior ou igual a 5.
    Reprovado nos demais casos."""
    if media >= 7:
        return 'Aprovado'
    elif media >= 5:
        return 'Recuperação'
    else:
        return 'Reprovado'

print(verificar_situacao(8.5))
print(verificar_situacao(6))
print(verificar_situacao(3))






























