continuar = 's'
while continuar.lower() == 's':
    numero = int(input('Digite um número: '))
    print(f'\n Tabuada do {numero}')
    for i in range(1, 11):
        print(f'{numero} x {i:2} = {numero * 1:3}')
    print()
    continuar = input('Deseja ver outra tabuada? (s/n): ')
print('Fim')