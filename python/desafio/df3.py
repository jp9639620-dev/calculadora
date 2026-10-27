# Desafio 3

x = int(input('Digite um número: '))
y = int(input('Digite outro número: '))
z = x + y

#print('A soma de', x, '+', y, 'é igual a', z)
print('A soma entre {} e {} é = {}'.format(x, y, z))
z = x - y
print('A subtração de', x, '-', y, 'é', z)

n = input('Digite algo: ')
print(n.isnumeric())
print(n.isalpha())
print(n.isalnum())

if n >= input('Digite um número: '):
    print('O número que você digitou é maior que 5')
else:
    print('O número que você digitou é menor que 5')



