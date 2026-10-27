import math

print('=' * 30)
print('CALCULADORA')
print('=' * 30)

print('1 - + adicão')
print('2 - - subtração')
print('3 - * Multipicação')
print('4 - / Divisão')

opcao = input ('Qual operação você deseja realizar: ')


n1 = float(input('Digite o primeiro n°: '))
n2 = float(input('Digite o segundo n°: '))

if opcao == '1':
   resultado = n1 + n2
   print(resultado)

elif opcao == '2':
    resultado = n1 - n2
    print(resultado)


elif opcao == '3':
    resultado =  n1 * n2
    print(resultado)

elif opcao == '4':
   resultado = n1 / n2
   print(resultado)
     
