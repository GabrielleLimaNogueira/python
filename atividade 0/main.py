num1 = float(input('Digite o primeiro número: '))
num2 = float(input('Digite o segundo número: '))
operador = input('Escolha uma operação + - * /: ')

if operador == "+":
    resultado = num1 + num2
    print(f'\n{num1} + {num2} = {resultado}')

elif operador == "-":
    resultado = num1 - num2
    print(f'\n{num1} - {num2} = {resultado}')

elif operador == "*":
    resultado = num1 * num2
    print(f'\n{num1} * {num2} = {resultado}')

elif operador == "/":
    if num2 == 0:
        print('\n Erro: divisão por zero não é permitido')
    else:
        resultado = num1 / num2
        print(f'\n{num1} / {num2} = {resultado:.2f}')
        # :.2f Limita o Float a ter apenas dois digitos decimais
else:
    print('\nOperação inválida. Use + - * /')