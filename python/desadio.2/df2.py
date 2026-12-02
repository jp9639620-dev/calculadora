# Escreva um programa que leia um númeor inteiro qualquer e peça
# para o usuário escolher qual será a base de converção:

# 1 para binário
# 2 para octal
# 3 para haxadecimal

cores = {'sublinhado.branco': '\033[4:30m',
'limpa':'\033[m'} 

import random
 
numero = random.randint(1,1000)
print('O número escolhido é {}' .format(numero))

print('1 - Binário')
print('2 - Octal')
print('3 haxadecimal')

usuario = input('Escolha a base de converção:\n')

if usuario == '1':
    num = bin(numero)
    print(num)
elif usuario == '2':
    num = oct(numero)
    print(num)
elif usuario =='3':
    num= hex(numero)
    print(num)


